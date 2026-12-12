// SPDX-License-Identifier: MIT OR Apache-2.0
// Compile unchanged against each checkout. Four bytes/site (Y, step, biome, bed).
use std::io::{self, Write};
use voxel_core::worldgen::{GenerationConfig, Generator, biome_v2, terrain_v5};

fn main() {
    let a: Vec<_> = std::env::args().skip(1).collect();
    let version = a[0].parse().unwrap();
    let seed = a[1].parse().unwrap();
    let [x0, z0, n, step] = std::array::from_fn(|i| a[i + 2].parse::<i32>().unwrap());
    let g = Generator::new(GenerationConfig { seed, version }).unwrap();
    let h = |x, z| terrain_v5::height_for(version, seed, x, z);
    let mut out = io::BufWriter::new(io::stdout().lock());
    for j in 0..n {
        for i in 0..n {
            let (x, z) = (x0 + i * step, z0 + j * step);
            let y = h(x, z);
            let slope = [h(x + 1, z), h(x - 1, z), h(x, z + 1), h(x, z - 1)]
                .map(|v| v.abs_diff(y))
                .into_iter()
                .max()
                .unwrap();
            let (biome, bed) = if i % 4 == 0 && j % 4 == 0 {
                let s = biome_v2::sample(&g, x, z).unwrap();
                (s.biome as u8, (s.height + 64) as u8)
            } else {
                (255, 255)
            };
            out.write_all(&[(y + 64) as u8, slope as u8, biome, bed])
                .unwrap();
        }
    }
}
