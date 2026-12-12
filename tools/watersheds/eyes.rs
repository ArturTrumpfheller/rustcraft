// SPDX-License-Identifier: MIT OR Apache-2.0
//! Check all cameras in each corresponding core, including the independent v17 build.
use voxel_core::{
    BlockPos,
    worldgen::{GenerationConfig, Generator},
};
fn main() {
    let version = std::env::args().nth(1).unwrap().parse().unwrap();
    for file in std::env::args().skip(2) {
        for row in std::fs::read_to_string(file).unwrap().lines().skip(1) {
            let fields: Vec<_> = row.split(',').collect();
            let seed = fields[1].parse().unwrap();
            let [x, y, z] = [2usize, 4, 3].map(|i| fields[i].parse::<i32>().unwrap());
            let g = Generator::new(GenerationConfig { seed, version }).unwrap();
            let block = g.block(BlockPos([x, y, z]));
            assert!(!block.is_solid() && block.fluid().is_none(), "{row}");
            println!("{version},{},{block:?}", fields[0]);
        }
    }
}
