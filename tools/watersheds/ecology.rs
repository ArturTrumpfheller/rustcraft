// SPDX-License-Identifier: MIT OR Apache-2.0
//! Fixed sparse census. Compare complete emitted slabs against final bed and biome.
use voxel_core::{
    Block, ChunkPos, LocalPos,
    worldgen::{GenerationConfig, Generator},
};

fn main() {
    let version = std::env::args().nth(1).unwrap().parse().unwrap();
    println!("generator,seed,cx,cz,wet_xz,water_voxels,wood,birch,spruce,leaves,plants");
    for seed in [0, 42, 2026, u64::MAX, 4137059, 861019] {
        let g = Generator::new(GenerationConfig { seed, version }).unwrap();
        for cz in (-225..226).step_by(50) {
            for cx in (-225..226).step_by(50) {
                let s = g.sampler([cx, cz]);
                let mut counts = [0usize; 31];
                let mut depths = [0i32; 256];
                for cy in g.world_height().chunks() {
                    let slab = s.chunk(ChunkPos([cx, cy, cz])).unwrap();
                    for i in 0..4096 {
                        let b = slab.get(LocalPos::new([i % 16, i / 256, i / 16 % 16]).unwrap());
                        counts[b as usize] += 1;
                        if b.fluid().is_some() {
                            assert_eq!(b, Block::WaterSource);
                            assert!(cy * 16 + (i / 256) as i32 <= 2);
                            depths[i as usize % 256] += 1;
                        }
                    }
                }
                for (i, d) in depths.iter().enumerate() {
                    let col = s
                        .biome_sample(cx * 16 + i as i32 % 16, cz * 16 + i as i32 / 16)
                        .unwrap();
                    assert_eq!(
                        *d,
                        (2 - col.height).max(0),
                        "{version} {seed} {cx} {cz} {i}"
                    );
                    assert_eq!(*d > 0, (12..=14).contains(&(col.biome as u8)));
                }
                let wet = depths.iter().filter(|d| **d > 0).count();
                let [water, wood, birch, spruce] = [
                    Block::WaterSource,
                    Block::Wood,
                    Block::BirchWood,
                    Block::SpruceWood,
                ]
                .map(|b| counts[b as usize]);
                let leaves: usize = [Block::Leaves, Block::BirchLeaves, Block::SpruceLeaves]
                    .map(|b| counts[b as usize])
                    .iter()
                    .sum();
                let plants: usize = counts[Block::TallGrass as usize..].iter().sum();
                println!(
                    "{version},{seed},{cx},{cz},{wet},{water},{wood},{birch},{spruce},{leaves},{plants}"
                );
            }
        }
    }
}
