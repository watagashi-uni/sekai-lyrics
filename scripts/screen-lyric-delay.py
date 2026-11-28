#!/usr/bin/env python3
"""Screen current lyric cues against archived vocal onsets without editing lyric assets.

Run `python3 scripts/screen-lyric-delay.py /tmp/lyric-delay.json`. Optional cached
consensus and ordered upstream comparison inputs add independent leads.
"""

import argparse
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from hashlib import sha256
from pathlib import Path
import json
import statistics
import subprocess
import unicodedata

from merge_common import rows as playback_rows


def read_json(path):
    return json.loads(path.read_bytes())


def text_key(value):
    return "".join(
        c
        for c in unicodedata.normalize("NFKC", value).casefold()
        if not c.isspace() and c not in "\u200b\u2060\ufeff"
    )


def round_ms(value):
    return round(value, 6)


def rows(song):
    result = []
    for row in playback_rows(song):
        words = row.get("words", [])
        result.append(
            {
                "text": row["text"],
                "start": row["start"],
                "wordStart": min((word["start"] for word in words), default=None),
                "wordCount": len(words),
            }
        )
    return result


class GitRead:
    def __init__(self, root):
        self.proc = subprocess.Popen(
            ["git", "cat-file", "--batch"],
            cwd=root,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
        )

    def read(self, path, base):
        self.proc.stdin.write(f"{base}:{path}\n".encode())
        self.proc.stdin.flush()
        header = self.proc.stdout.readline().split()
        if header[-1:] == [b"missing"]:
            return None
        if len(header) != 3 or header[1] != b"blob":
            raise ValueError(f"bad git header for {path}")
        data = self.proc.stdout.read(int(header[2]))
        if self.proc.stdout.read(1) != b"\n":
            raise ValueError(f"truncated git output for {path}")
        return json.loads(data)

    def close(self):
        self.proc.stdin.close()
        self.proc.wait()


def match(old_rows, current_rows):
    old_keys = [text_key(row["text"]) for row in old_rows]
    new_keys = [text_key(row["text"]) for row in current_rows]
    old_dupes = Counter(old_keys)
    new_dupes = Counter(new_keys)
    same_text_everywhere = old_keys == new_keys
    pairs = []
    for old, current, length in SequenceMatcher(
        None, old_keys, new_keys, autojunk=False
    ).get_matching_blocks():
        for delta in range(length):
            i, j = old + delta, current + delta
            key = old_keys[i]
            if not key:
                continue
            # Leave a repeated text unresolved near a structural change unless the complete
            # text sequence is the same or at least one immediate neighbor uniquely anchors it.
            unique_context = (
                delta > 0
                and old_dupes[old_keys[i - 1]] == new_dupes[new_keys[j - 1]] == 1
            ) or (
                delta + 1 < length
                and old_dupes[old_keys[i + 1]] == new_dupes[new_keys[j + 1]] == 1
            )
            if (
                same_text_everywhere
                or old_dupes[key] == new_dupes[key] == 1
                or unique_context
            ):
                pairs.append((i, j))
    return pairs, same_text_everywhere


def old_line_basis(old_rows, plan):
    report_changes = {item["line"]: item for item in plan.get("changes", [])}
    by_index = {}
    suspect = set()
    for i, row in enumerate(old_rows):
        source = report_changes.get(i)
        if source is None:
            by_index[i] = row["start"]
            continue
        if text_key(source.get("text", "")) != text_key(row["text"]):
            suspect.add(i)
            continue
        if abs(source["after"][0] - row["start"]) > 0.03:
            suspect.add(i)
            continue
        by_index[i] = source["before"][0]
    return by_index, suspect


def common_estimate(raw, shifts, old_n, complete, limit=0.06):
    if raw is None or not old_n:
        return {"status": "no_historical_statistic"}
    if not complete or len(shifts) < old_n:
        return {
            "status": "coverage_or_phase_unknown",
            "historicalSamples": old_n,
            "pairedCues": len(shifts),
            "pairedCueShiftBounds": [round_ms(min(shifts)), round_ms(max(shifts))]
            if shifts
            else None,
        }
    low, high = min(shifts), max(shifts)
    # For an unknown subset of these rows, subtracting a bounded cue shift
    # moves the old median by between the global minimum and maximum shift.
    interval = [round_ms(low - raw), round_ms(high - raw)]
    out = {
        "historicalSamples": old_n,
        "pairedCues": len(shifts),
        "historicalAudioMinusCue": raw,
        "currentDisplayMinusAudioBounds": interval,
        "pairedCueShiftBounds": [round_ms(low), round_ms(high)],
    }
    if high - low > limit:
        out["status"] = "nonuniform_cue_shifts"
        return out
    out.update(
        {
            "status": "reconciled_common_phase",
            "currentDisplayMinusAudio": round_ms(statistics.median(shifts) - raw),
            "phaseConfidence": "complete_row_identities_and_near_uniform_shifts",
            "uniformityToleranceSeconds": limit,
        }
    )
    return out


def song_result(entry, older, plan, current, historical_catalog):
    mid = entry["musicId"]
    new_rows = rows(current)
    info = {
        "musicId": mid,
        "currentTitle": entry["title"],
        "currentFormat": current["format"],
        "currentVocalId": current.get("vocalId"),
        "currentAssetbundle": current.get("assetbundle") or entry.get("assetbundle"),
        "currentLineCount": len(new_rows),
        "currentWordTimedLines": sum(x["wordCount"] > 0 for x in new_rows),
        "currentWordUnits": sum(x["wordCount"] for x in new_rows),
    }
    if not plan or older is None:
        return {**info, "status": "no_corresponding_historical_model_or_playback"}
    old_rows = rows(older)
    info.update(
        {
            "historicalTitle": plan["title"],
            "historicalFormat": older["format"],
            "historicalVocalId": plan["vocalId"],
            "historicalAssetbundle": plan.get("assetbundle"),
            "historicalLineCount": len(old_rows),
            "historicalWordTimedLines": sum(x["wordCount"] > 0 for x in old_rows),
            "historicalWordUnits": sum(x["wordCount"] for x in old_rows),
            "historicalFlag": plan.get("songFlag"),
            "historicalLaterNote": plan.get("laterNote"),
            "historicalCtc": plan.get("ctcOffset"),
        }
    )
    model_vocal = plan.get("vocalId")
    current_vocal = info["currentVocalId"]
    old_vocal = older.get("vocalId")
    current_bundle = info["currentAssetbundle"]
    old_catalog_bundle = historical_catalog.get(mid, {}).get("assetbundle")
    old_bundle = older.get("assetbundle") or old_catalog_bundle
    model_bundle = plan.get("assetbundle")
    explicit_assets = {
        x for x in (current_bundle, old_bundle, old_catalog_bundle, model_bundle) if x
    }
    if len(explicit_assets) > 1:
        return {
            **info,
            "status": "game_assetbundle_mismatch",
            "observedAssetbundles": sorted(explicit_assets),
        }
    same_vocal = model_vocal and current_vocal == old_vocal == model_vocal
    same_bundle = (
        model_vocal
        and current_bundle
        and current_bundle == old_bundle == model_bundle
        and current_vocal in (None, model_vocal)
        and old_vocal in (None, model_vocal)
    )
    if not (same_vocal or same_bundle):
        return {**info, "status": "vocal_id_mismatch_or_unknown"}
    pairs, same = match(old_rows, new_rows)
    basis, suspect = old_line_basis(old_rows, plan)
    report_stats = plan.get("ctcOffset") or {}
    direct_stats = []
    word_stats = []
    for i, j in pairs:
        if i in basis:
            direct_stats.append(new_rows[j]["start"] - basis[i])
        if (
            old_rows[i]["wordStart"] is not None
            and new_rows[j]["wordStart"] is not None
        ):
            word_stats.append(new_rows[j]["wordStart"] - old_rows[i]["wordStart"])
    all_eligible = len(pairs) == len(old_rows) == len(new_rows) and not suspect
    old_word_n = sum(r["wordStart"] is not None for r in old_rows)
    matched_word_pairs = len(word_stats) == old_word_n
    info.update(
        {
            "recordingMatch": (
                "same_vocal_id_and_compatible_assetbundle"
                if same_vocal
                else "matching_game_assetbundle_with_missing_vocal_id"
            ),
            "rowMatched": len(pairs),
            "fullTextSequenceMatched": same,
            "unresolvedHistoricalChangeRows": sorted(suspect),
            "commonLineEstimate": common_estimate(
                report_stats.get("all"),
                direct_stats,
                report_stats.get("n", 0),
                all_eligible,
            ),
            "commonWordEstimate": common_estimate(
                report_stats.get("wordRows"),
                word_stats,
                report_stats.get("nWordRows", 0),
                matched_word_pairs,
            ),
        }
    )
    if any(
        info[k]["status"] == "reconciled_common_phase"
        for k in ("commonLineEstimate", "commonWordEstimate")
    ):
        info["status"] = "historical_common_phase_reconciled"
    elif pairs:
        info["status"] = "row_links_only_current_phase_unknown"
    else:
        info["status"] = "no_unambiguous_row_mapping"
    return info


def rankings(records, min_n):
    out = {}
    for subgroup, key in [
        ("word", "commonWordEstimate"),
        ("line", "commonLineEstimate"),
    ]:
        delay = []
        lead = []
        for row in records:
            report = row.get(key, {})
            if (
                report.get("status") != "reconciled_common_phase"
                or report["historicalSamples"] < min_n
            ):
                continue
            low, high = report["currentDisplayMinusAudioBounds"]
            if low >= 0.12 or high <= -0.12:
                dest = delay if low >= 0.12 else lead
                dest.append(
                    {
                        "musicId": row["musicId"],
                        "title": row["currentTitle"],
                        "delayEstimate": report["currentDisplayMinusAudio"],
                        "delayBounds": [low, high],
                        "historicalSamples": report["historicalSamples"],
                        "wordTimedLines": row["currentWordTimedLines"],
                        "totalLines": row["currentLineCount"],
                    }
                )
        delay.sort(
            key=lambda x: (-x["delayBounds"][0], -x["historicalSamples"], x["musicId"])
        )
        lead.sort(
            key=lambda x: (x["delayBounds"][1], -x["historicalSamples"], x["musicId"])
        )
        out[subgroup] = {"lateCandidates": delay, "earlyCandidates": lead}
    return out


def local_onset_candidates(records, reviewed):
    candidates = []
    for record in records:
        mid = record["musicId"]
        status = reviewed.get(mid, {}).get("status")
        if not record["currentWordTimedLines"] or status in {
            "clock_corrected",
            "no_delay_confirmed",
        }:
            continue
        by_row = defaultdict(list)
        for job in record.get("archivedConsensus", []):
            for sample in job["samples"]:
                if (
                    sample["displayMinusOnset"] >= 0.45
                    and sample["modelConfidence"] >= 0.8
                ):
                    by_row[sample["row"]].append({**sample, "jobId": job["jobId"]})
        if len(by_row) < 2:
            continue
        samples = [
            max(by_row[row], key=lambda sample: sample["modelConfidence"])
            for row in sorted(by_row)
        ]
        candidates.append(
            {"musicId": mid, "title": record["currentTitle"], "samples": samples}
        )
    return sorted(candidates, key=lambda song: (-len(song["samples"]), song["musicId"]))


def archived_consensus(directory):
    by_song = defaultdict(list)
    if directory is None:
        return by_song
    for path in sorted(directory.glob("*/evidence/consensus-report.json")):
        report = read_json(path)
        if report.get("method") != "vocal_asr_anchored_ctc":
            continue
        music_id, vocal_id, _ = report["job_id"].split("-", 2)
        if int(music_id) != report["music_id"]:
            continue
        by_song[int(music_id)].append(
            (int(vocal_id), path.relative_to(directory), report)
        )
    return by_song


def compare_consensus(current, vocal, candidates):
    local_rows = rows(current)
    results = []
    for vocal_id, path, report in candidates:
        if (
            vocal_id != vocal
            or abs(report["duration"] - current["duration"]) > 0.15
        ):
            continue
        aligned = sorted(report.get("aligned", []), key=lambda row: row["index"])
        pairs, _ = match(aligned, local_rows)
        samples = []
        for source_row, target_row in pairs:
            observed = aligned[source_row]
            if (
                observed.get("status") != "accepted"
                or observed.get("mean_score", 0) < 0.65
                or observed.get("confident_char_fraction", 0) < 0.6
            ):
                continue
            cue = local_rows[target_row]
            start = cue["wordStart"] if cue["wordStart"] is not None else cue["start"]
            # Differences over twice the manual-review window are often a mismatched repeat or cut.
            if abs(start - observed["start"]) > 2.0:
                continue
            samples.append(
                {
                    "row": target_row,
                    "currentStart": start,
                    "modelOnset": observed["start"],
                    "displayMinusOnset": round_ms(start - observed["start"]),
                    "modelConfidence": observed["mean_score"],
                }
            )
        apparent = [s["displayMinusOnset"] for s in samples]
        parts = [
            samples[len(samples) * i // 3 : len(samples) * (i + 1) // 3]
            for i in range(3)
        ]
        phase_medians = [
            round_ms(statistics.median(s["displayMinusOnset"] for s in part))
            if len(part) >= 2
            else None
            for part in parts
        ]
        enough = (
            len(samples) >= 6
            and samples[-1]["modelOnset"] - samples[0]["modelOnset"] >= 30
        )
        results.append(
            {
                "archive": f"yokohama:/data/watagashi/lyrics-alignment-trial/full-catalog/gpu-queue/{path}",
                "jobId": report["job_id"],
                "credibleSampleCount": len(samples),
                "medianDisplayMinusOnset": round_ms(statistics.median(apparent))
                if apparent
                else None,
                "orderedThirdMedians": phase_medians,
                "lateLead": enough
                and (
                    sum(x is not None and x >= 0.2 for x in phase_medians) >= 2
                    or any(x is not None and x >= 0.36 for x in phase_medians)
                ),
                "samples": samples,
            }
        )
    return results


def reviewed_songs(root, batches):
    latest = {}
    for batch in batches:
        path = root / batch
        for song in read_json(path)["songs"]:
            music_id = song["musicId"]
            archive = song["archiveReview"]
            after = (
                archive.get("afterSha256")
                or archive.get("playbackAfterSha256")
                or archive.get("releaseCompared", {}).get("afterSha256")
            )
            assessment = song.get("delayReviewStatus", "clock_corrected")
            latest[music_id] = (batch, assessment, after)
    result = {}
    for music_id, (batch, assessment, after) in latest.items():
        current = root / "lyrics" / f"{music_id:04}" / "lyrics.json"
        if not after or after != sha256(current.read_bytes()).hexdigest():
            raise ValueError(
                f"review evidence does not match current playback for {music_id}: {batch}"
            )
        result[music_id] = {"evidence": batch, "status": assessment}
    return result


def main():
    opts = argparse.ArgumentParser()
    opts.add_argument("output", type=Path)
    opts.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    opts.add_argument("--base", default="ab13e68d495ffe0e2ade208c6276abbf8f318681")
    opts.add_argument("--consensus-dir", type=Path)
    opts.add_argument("--ordered-upstream-comparison", type=Path)
    opts.add_argument("--review-batch", action="append", default=[],
                      help="Review history in order, with the current review last for each song.")
    opts.add_argument("--date")
    a = opts.parse_args()
    repo = a.repo
    catalog = read_json(repo / "catalog.json")["songs"]
    g = GitRead(repo)
    history = g.read("reports/start-calibration-2026-11.json", a.base)["songs"]
    old_cat = {x["musicId"]: x for x in g.read("catalog.json", a.base)["songs"]}
    found = []
    consensus = archived_consensus(a.consensus_dir)
    verified = reviewed_songs(repo, a.review_batch)
    upstream_report = (
        read_json(a.ordered_upstream_comparison)
        if a.ordered_upstream_comparison
        else {}
    )
    upstream = {s["musicId"]: s for s in upstream_report.get("songs", [])}
    try:
        for entry in catalog:
            key = f"{entry['directory']}/lyrics.json"
            current = read_json(repo / key)
            plan = history.get(str(entry["musicId"]))
            older = g.read(key, a.base) if plan else None
            result = song_result(entry, older, plan, current, old_cat)
            if entry["musicId"] in verified:
                result["review"] = verified[entry["musicId"]]
            vocal = current.get("vocalId")
            if result.get("recordingMatch") == "matching_game_assetbundle_with_missing_vocal_id":
                vocal = result["historicalVocalId"]
            comparison = compare_consensus(current, vocal, consensus.get(entry["musicId"], []))
            if comparison:
                result["archivedConsensus"] = comparison
            lead = upstream.get(entry["musicId"])
            if lead is not None:
                result["upstreamComparison"] = {
                    key: lead[key]
                    for key in (
                        "class_",
                        "upstreamVerdict",
                        "exactMatchedRows",
                        "recordingDisposition",
                        "sampleStats",
                        "phaseStats",
                    )
                    if key in lead
                }
            found.append(result)
    finally:
        g.close()
    ranking = rankings(found, min_n=6)
    archived_leads = [
        s["musicId"]
        for s in found
        if any(r["lateLead"] for r in s.get("archivedConsensus", []))
    ]
    upstream_leads = upstream_report.get("candidateMusicIds", [])
    leads = (
        set(archived_leads)
        | set(upstream_leads)
        | {
            item["musicId"]
            for group in ranking.values()
            for item in group["lateCandidates"]
        }
    )
    # A local correction can invalidate the old aggregate before the audio review is complete.
    leads.update(
        mid
        for mid, review in verified.items()
        if review["status"] in {
            "confirmed_late_pending_mapping",
            "local_correction_followup",
        }
    )
    report = {
        "date": a.date,
        "baselineCommit": a.base,
        "historicalEvidence": "reports/start-calibration-2026-11.json",
        "upstreamComparison": {
            key: upstream_report[key]
            for key in (
                "upstreamCommit",
                "auditSha256",
                "comparisonOrigin",
                "sourceMethod",
                "coverage",
            )
            if key in upstream_report
        },
        "currentHead": subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=repo, text=True
        ).strip(),
        "currentRead": "working tree, including any local data changes",
        "meaning": "positive = stored display is later than historical audio onset; all offsets are historical screening, not adoption evidence",
        "matching": {
            "identity": "current, baseline and archived model vocalId agree with compatible assetbundles; missing vocal IDs may use one explicitly matching game assetbundle across all three",
            "rows": "ordered exact NFKC text without whitespace; shifted identical repeats require a unique adjacent anchor",
            "phase": "only inherit aggregate where possible sample rows reconcile to one phase within 60ms. Retain explicit model rows even when phase is unknown.",
            "rank": "conservative signed bound of at least 120ms and at least six contributing historical samples",
            "local": "for word-timed recordings awaiting direct review, at least two distinct archived rows with a candidate delay of 450ms or more and model confidence of at least 0.8",
        },
        "population": {
            "catalogSongs": len(catalog),
            "modelReportSongs": len(history),
            "currentLines": sum(d["currentLineCount"] for d in found),
            "currentWordTimedLines": sum(d["currentWordTimedLines"] for d in found),
            "currentWordUnits": sum(d["currentWordUnits"] for d in found),
            "statuses": dict(Counter(x["status"] for x in found)),
            "linePhaseStatuses": dict(
                Counter(
                    x.get("commonLineEstimate", {}).get("status", "unavailable")
                    for x in found
                )
            ),
            "wordPhaseStatuses": dict(
                Counter(
                    x.get("commonWordEstimate", {}).get("status", "unavailable")
                    for x in found
                )
            ),
            "matchedRows": sum(d.get("rowMatched", 0) for d in found),
            "archivedConsensusJobsRead": sum(len(jobs) for jobs in consensus.values()),
            "songsWithSameVocalConsensus": sum(
                bool(d.get("archivedConsensus")) for d in found
            ),
            "matchedConsensusOnsets": sum(
                r["credibleSampleCount"]
                for d in found
                for r in d.get("archivedConsensus", [])
            ),
        },
        "rankings": ranking,
        "additionalArchivedConsensusLeads": archived_leads,
        "independentOrderedComparisonLeads": upstream_leads,
        "directReviews": verified,
        "remainingLocalOnsetLeads": local_onset_candidates(found, verified),
        "remainingLateLeads": sorted(
            leads
            - {
                mid
                for mid, review in verified.items()
                if review["status"] in {"clock_corrected", "no_delay_confirmed"}
            }
        ),
        "songs": found,
    }
    # Keep rows diffable while avoiding multi-megabyte pretty-printed samples.
    songs = report.pop("songs")
    headers = json.dumps(report, ensure_ascii=False, indent=2).removesuffix("\n}")
    lines = ",\n".join(
        "    " + json.dumps(song, ensure_ascii=False, separators=(",", ":"))
        for song in songs
    )
    a.output.write_text(headers + ',\n  "songs": [\n' + lines + "\n  ]\n}\n")
    print(json.dumps(report["population"], ensure_ascii=False, indent=2))
    for k, b in ranking.items():
        print(k, {n: len(items) for n, items in b.items()}, b["lateCandidates"][:8])
    print("local onset candidates", len(report["remainingLocalOnsetLeads"]))


if __name__ == "__main__":
    main()
