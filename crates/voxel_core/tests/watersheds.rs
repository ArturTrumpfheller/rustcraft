// SPDX-License-Identifier: MIT OR Apache-2.0
#[allow(dead_code)]
#[path = "../examples/support/worldgen_audit.rs"]
mod audit;
use voxel_core::{
    BlockPos, ChunkPos, LocalPos,
    worldgen::{GenerationConfig, Generator, biome_v2},
};

#[test]
fn full_columns_pin_new_geometry_and_biomes() {
    for line in include_str!("fixtures/columns-v18.csv").lines().skip(1) {
        let v: Vec<_> = line.split(',').collect();
        let seed = v[0].parse().unwrap();
        let g = Generator::new(GenerationConfig { seed, version: 18 }).unwrap();
        let c = [v[1].parse().unwrap(), v[2].parse().unwrap()];
        assert_eq!(
            audit::crc(&audit::column(&g, c)),
            v[3].parse::<u32>().unwrap(),
            "{line}"
        );
        assert_eq!(
            g.biome(c[0] * 16 + 8, c[1] * 16 + 8).unwrap() as u8,
            v[4].parse::<u8>().unwrap(),
            "{line}"
        );
    }
}

#[test]
fn real_ecosystems_on_the_final_water_bed_and_supported_plants() {
    let g = Generator::new(GenerationConfig {
        seed: 42,
        version: 18,
    })
    .unwrap();
    // First occurrence of each biome on the seed-42 64-block ecology grid.
    for (id, [x, z]) in [
        [-4032, -4096],
        [3584, -3776],
        [-3264, -4032],
        [-896, -4096],
        [832, -4096],
        [-2240, -2944],
        [-4096, -4096],
        [-192, -4096],
        [-2176, -2752],
        [896, -4096],
        [-3072, -3136],
        [-960, -4032],
        [-3072, -4096],
        [1728, -4096],
        [1856, -4096],
    ]
    .into_iter()
    .enumerate()
    {
        let b = biome_v2::sample(&g, x, z).unwrap();
        assert_eq!(b.biome as usize, id);
        assert_eq!(id >= 12, b.height < 2);
        let report = audit::audit(42, 18, [x / 16, z / 16]);
        assert!(report.findings.is_empty(), "{:#?}", report.findings);
    }
}

#[test]
fn concurrent_reverse_slabs_point_first_and_both_signed_rims() {
    for c in [[-1, -1], [68, -52], [-1511, 1250], [2047, -2048]] {
        let g = Generator::new(GenerationConfig {
            seed: 42,
            version: 18,
        })
        .unwrap();
        let a = g.sampler(c);
        let b = g.sampler(c);
        for dx in [-1, 0, 15, 16] {
            for dz in [-1, 0, 15, 16] {
                let (x, z) = (c[0] * 16 + dx, c[1] * 16 + dz);
                let sample = biome_v2::sample(&g, x, z);
                assert_eq!(a.biome_sample(x, z), sample);
                assert_eq!(g.height(x, z), sample.map(|s| s.height));
                if let Some(s) = sample {
                    let neighbor = g.sampler([x.div_euclid(16), z.div_euclid(16)]);
                    for y in [s.height, s.height - 1, 2, -32] {
                        let p = BlockPos([x, y, z]);
                        assert_eq!(a.block(p), neighbor.block(p), "{p:?}");
                    }
                }
            }
        }
        std::thread::scope(|scope| {
            for offset in 0..2 {
                let (a, b) = (&a, &b);
                scope.spawn(move || {
                    for cy in (-4 + offset..12).step_by(2).rev() {
                        let cp = ChunkPos([c[0], cy, c[1]]);
                        let slab = b.chunk(cp).unwrap();
                        for i in 0..4096 {
                            let lp = LocalPos::new([i % 16, i / 256, i / 16 % 16]).unwrap();
                            assert_eq!(
                                slab.get(lp),
                                a.block(cp.block_position(lp).unwrap()),
                                "{cp:?} {lp:?}"
                            );
                        }
                    }
                });
            }
        });
    }
}
