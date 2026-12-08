#!/usr/bin/env python3
"""Check that one batch publishes exactly its five replayed experiments and collateral."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

from verify_archive import digest, replay, require, safe_name


IDS = {
    35: ("T112", "T113", "T114", "G176", "G177"),
    36: ("T115", "T116", "G178", "G179", "G180"),
    37: ("T117", "T118", "T119", "G181", "G182"),
    38: ("T120", "T121", "G183", "G184", "G185"),
    39: ("T122", "T123", "T124", "G186", "G187"),
    40: ("T125", "T126", "G188", "G189", "G190"),
    41: ("T127", "T128", "T129", "G191", "G192"),
    42: ("T130", "T131", "G193", "G194", "G195"),
    43: ("T132", "T133", "T134", "G196", "G197"),
    44: ("T135", "T136", "G198", "G199", "G200"),
    45: ("T137", "T138", "T139", "G201", "G202"),
    46: ("T140", "T141", "G203", "G204", "G205"),
    47: ("T142", "T143", "T144", "G206", "G207"),
    48: ("T145", "T146", "G208", "G209", "G210"),
    49: ("T147", "T148", "T149", "G211", "G212"),
    50: ("T150", "T151", "G213", "G214", "G215"),
    51: ("T152", "T153", "T154", "G216", "G217"),
    52: ("T155", "T156", "G218", "G219", "G220"),
    53: ("T157", "T158", "T159", "G221", "G222"),
    54: ("T160", "T161", "G223", "G224", "G225"),
    55: ("T162", "T163", "T164", "G226", "G227"),
    56: ("T165", "T166", "G228", "G229", "G230"),
    57: ("T167", "T168", "T169", "G231", "G232"),
    58: ("T170", "T171", "G233", "G234", "G235"),
    59: ("T172", "T173", "T174", "G236", "G237"),
    60: ("T175", "T176", "G238", "G239", "G240"),
    61: ("T177", "T178", "T179", "G241", "G242"),
    62: ("T180", "T181", "G243", "G244", "G245"),
}


def check(root, batch, repeat):
    released = []
    repo_files = []
    doc = root/"docs"/f"B{batch}.md"
    doc_text = doc.read_text()
    for exp in IDS[batch]:
        directory = root/"experiments"/exp
        archive = root/"project"/f"{exp}_experiment.zip"
        require(archive.name in doc_text and f"experiments/{exp}/" in doc_text,
                f"batch guide lacks a report or an archive for {exp}")
        files = {p.relative_to(directory).as_posix()
                 for p in directory.rglob("*") if p.is_file()}
        with zipfile.ZipFile(archive) as zf:
            entries = {safe_name(f.filename) for f in zf.infolist() if not f.is_dir()}
            require(entries == files, f"ZIP/public-file mismatch in {exp}: {sorted(entries^files)}")
            for name in entries:
                with zf.open(name) as stream:
                    checksum = hashlib.file_digest(stream, "sha256").hexdigest()
                require(checksum == digest(directory/name), f"ZIP differs from public {exp}/{name}")
                repo_files.append(f"experiments/{exp}/{name}")
        repo_files.append(f"project/{archive.name}")
        released.append(replay(archive) if repeat else {
            "id": exp, "files": len(files), "archive_sha256": digest(archive)})
    checksum_file = root/"docs"/f"B{batch}_checksums.sha256"
    covered = set()
    for row in checksum_file.read_text().splitlines():
        m = re.fullmatch(r"([0-9a-f]{64}) [ *](.+)", row)
        require(m, f"malformed SHA row {row!r}")
        name = safe_name(m[2].removeprefix("./"))
        require(name not in covered, f"duplicate batch SHA for {name}")
        require(digest(root/name) == m[1], f"batch SHA mismatch for {name}")
        covered.add(name)
    for exp in IDS[batch]:
        require(f"project/{exp}_experiment.zip" in covered, f"batch SHA missing archive {exp}")
    return {"batch": batch, "public_archive_mirrors": released, "batch_sha_entries": len(covered),
            "public_experiment_paths": len(repo_files)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("batch", type=int, choices=sorted(IDS))
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    print(json.dumps(check(args.checkout, args.batch, args.replay), sort_keys=True))


if __name__ == "__main__":
    main()
