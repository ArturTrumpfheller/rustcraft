// SPDX-License-Identifier: MIT OR Apache-2.0
//! Untimed setup is limited to parsing. Fresh generator for each path.
//! Alternate worlds so a repeated run cannot time only cached terrain nodes.
use std::{hint::black_box, time::Instant};
use voxel_core::{
    ChunkPos,
    worldgen::{GenerationConfig, Generator},
};
fn main() {
    let version = std::env::args().nth(1).unwrap().parse().unwrap();
    println!("scene,pass,seed,cx,cz,sequence,elapsed_us,bed,biome");
    for pass in 0..4 {
        for (scene, seed, cx, cz) in [
            ("beach", 42, 208, -204),
            ("far", 861019, 1179, -921),
            ("summit", 42, 84, -232),
            ("held", 4137059, 113, -207),
            ("shore", 42, 212, -188),
            ("forest", 0, 128, -252),
        ] {
            let start = Instant::now();
            let g = Generator::new(GenerationConfig { seed, version }).unwrap();
            let mut rows = Vec::new();
            for index in 0..25 {
                let col = if index == 0 {
                    [cx, cz]
                } else {
                    let i = if pass % 2 == 0 {
                        index - 1
                    } else {
                        25 - index - 1
                    };
                    let i = if i >= 12 { i + 1 } else { i };
                    [cx - 2 + i % 5, cz - 2 + i / 5]
                };
                let begin = if index == 0 { start } else { Instant::now() };
                let sampler = g.sampler(col);
                for y in g.world_height().chunks() {
                    black_box(sampler.chunk(ChunkPos([col[0], y, col[1]])).unwrap());
                }
                let us = begin.elapsed().as_secs_f64() * 1e6;
                let b = sampler
                    .biome_sample(col[0] * 16 + 8, col[1] * 16 + 8)
                    .unwrap();
                rows.push((col, us, b));
            }
            for (i, ([x, z], us, b)) in rows.into_iter().enumerate() {
                println!(
                    "{scene},{pass},{seed},{x},{z},{i},{us:.3},{},{}",
                    b.height, b.biome as u8
                );
            }
        }
    }
}
