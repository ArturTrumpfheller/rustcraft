#!/usr/bin/env bash
# SPDX-License-Identifier: MIT OR Apache-2.0
# Run from repository root with X11/Wayland and a working wgpu adapter.
set -eu
work=$(realpath "$1")
out=docs/performance/slice43-alternative/raw
mkdir -p "$work/client/examples" "$work/ppm"
cp -r client/src "$work/client/"
case "$2" in
    batch)
        python3 tools/watersheds/gallery.py "$work/client/examples/batch.rs"
        profile=debug
        ;;
    survey)
        python3 tools/watersheds/gallery.py "$work/client/examples/survey.rs"
        profile=release
        ;;
    frames)
        sed '/intervals.sort_by/i\        println!("INTERVALS {:?}", intervals);' \
            client/examples/terrain_gallery.rs > "$work/client/examples/frames.rs"
        profile=release
        ;;
    measure)
        for v in 16 17 18 18 17 16; do
            "$work/frames$v" 42 -2560 -3712 0 --radius=4 --generator="$v" \
                --eye=-2560,26,-3712 --direction=0,-0.23,-1 --capture-frames=120 \
                --capture="$work/timed-$v.ppm"
        done | grep -E '^(CAVE_CAMERA|TERRAIN_SCENE|INTERVALS|CAPTURE_FRAME_MS)' > "$out/frames.txt"
        exit
        ;;
    *) exit 2 ;;
esac
deps=target/$profile/deps
for v in 18 17 16; do
    case "$v" in
        16) d="$work/a/target" ;;
        17) d="$work/b/target" ;;
        18) d="$work/final" ;;
    esac
    core=$d/release/deps
    name=$2
    if [ "$2" = survey ]; then name=survey-view; fi
    CARGO_MANIFEST_DIR=$PWD/client rustc --edition=2024 "$work/client/examples/$2.rs" \
        -L dependency="$core" -L dependency="$deps" \
        --extern bevy="$(ls "$deps"/libbevy-*.rlib | head -1)" \
        --extern voxel_core="$(ls "$core"/libvoxel_core-*.rlib | head -1)" \
        -C strip=debuginfo -o "$work/$name$v"
    if [ "$2" = survey ]; then
        "$work/survey-view$v" "$out/survey-views.csv" "$v" "$work/ppm" > "$work/extra$v.log" 2>&1
    elif [ "$2" = batch ]; then
        "$work/batch$v" "$out/views.csv" "$v" "$work/ppm" > "$work/cap$v.log" 2>&1
    fi
done
