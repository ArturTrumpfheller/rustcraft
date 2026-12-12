// SPDX-License-Identifier: MIT OR Apache-2.0
//! Generator 18. Long, warped divides and independent low-gradient valley
//! corridors. Relief is evaluated on the same absolute grid as surface density.
use super::terrain_v4::{self, Parameters, Profile, gradient2, lerp, mul, ramp, spline};
use std::cell::Cell;

const Q: i32 = 4096;
const STEP: i32 = 4;

fn node(seed: u64, x: i32, z: i32) -> Parameters {
    let u = (i64::from(4 * x + 3 * z) * i64::from(Q) / 5) as i32;
    let v = (i64::from(4 * z - 3 * x) * i64::from(Q) / 5) as i32;
    let n = |s, id| gradient2(seed, u, v, s, s, id);
    // Keep continental identity recognizable, roughen the shelf locally.
    let c = (4 * n(1536, 0xb001) + 2 * n(640, 0xb002) + n(256, 0xb003)) / 7;
    let e = (5 * n(880, 0xb004) + 2 * n(400, 0xb005) + n(184, 0xb006)) / 8;
    let shelf = spline(
        c,
        &[
            (-4096, -32),
            (-1700, -18),
            (-920, -2),
            (-560, 6),
            (0, 12),
            (1700, 21),
            (4096, 29),
        ],
    );
    let inland = ramp(c, -850, 180);
    let shore = Q - ramp((c + 750).abs(), 120, 850);
    let base = shelf + mul(shore, 3 * n(132, 0xd001) + n(52, 0xd002));

    // Two crossing structural grains. A slowly varying blend breaks up the
    // preferred axis. A pass between ranges need not descend all the way to sea.
    let a = u + 62 * n(544, 0xd003) + 13 * n(172, 0xd004);
    let b = v + 62 * n(544, 0xd005) + 13 * n(172, 0xd006);
    let grain = ramp(n(1200, 0xd007), -1300, 1300);
    let ridge = |s, t, id| {
        lerp(
            gradient2(seed, a, b, s, t, id),
            gradient2(seed, a, b, t, s, id + 1),
            grain,
        )
    };
    let w =
        (5 * ridge(212, 620, 0xd010) + 2 * ridge(108, 270, 0xd012) + ridge(52, 119, 0xd014)) / 8;
    let divide = spline(
        w,
        &[
            (-4096, 6),
            (-1900, 10),
            (-900, 20),
            (0, 51),
            (1100, 99),
            (2200, 141),
            (4096, 171),
        ],
    );
    // A broad bottom near the zero crossing, with asymmetric shoulders
    // supplied by the independent upland fields. This is dry topography.
    let drainage = (4 * gradient2(seed, a, b, 450, 450, 0xd020) + n(196, 0xd021)) / 5;
    let shoulder = ramp(drainage.abs(), 80, 1850);
    let uplift = ramp(-e, 630, 1960);
    let hills = ramp(-e, -410, 1070);
    let roll = 3 * n(228, 0xd030) + n(91, 0xd031);
    let foothill = 11 * Q + 12 * n(152, 0xd032) + 5 * n(68, 0xd033);
    let high = mul(divide, lerp(Q / 4, Q + Q / 12, shoulder)) + 7 * n(49, 0xd034);
    let relief = lerp(mul(hills, foothill), high, uplift);
    let crag = mul(mul(inland, uplift), mul(shoulder, ramp(w, 0, 1560)));
    let height = base + mul(inland, roll + relief) + mul(crag, 4 * n(23, 0xd035));
    let extra = (height - 134 * Q).max(0);
    let offset =
        height - extra + (i64::from(extra) * 30 * i64::from(Q) / i64::from(extra + 30 * Q)) as i32;
    Parameters {
        continentalness: c,
        erosion: e,
        weirdness: w,
        offset,
        amplitude: mul(crag, 12 * Q),
    }
}

// 64-block working set per thread. Keep the complete key: aliases (including
// consecutive worlds in one worker) can evict a sample but never change it.
type Entry = Option<(u64, i32, i32, Parameters)>;
thread_local! {
    static NODES: [Cell<Entry>; 256] = const { [const { Cell::new(None) }; 256] };
}
fn cached(seed: u64, x: i32, z: i32) -> Parameters {
    NODES.with(|nodes| {
        let slot = &nodes[((x & 15) + 16 * (z & 15)) as usize];
        if let Some((s, i, j, p)) = slot.get()
            && (s, i, j) == (seed, x, z)
        {
            return p;
        }
        let p = node(seed, x * STEP, z * STEP);
        slot.set(Some((seed, x, z, p)));
        p
    })
}
fn blend(a: Parameters, b: Parameters, t: i32) -> Parameters {
    Parameters {
        continentalness: lerp(a.continentalness, b.continentalness, t),
        erosion: lerp(a.erosion, b.erosion, t),
        weirdness: lerp(a.weirdness, b.weirdness, t),
        offset: lerp(a.offset, b.offset, t),
        amplitude: lerp(a.amplitude, b.amplitude, t),
    }
}
pub fn parameters(seed: u64, x: i32, z: i32) -> Parameters {
    let [i, j] = [x, z].map(|v| v.div_euclid(STEP));
    let [fx, fz] = [x, z].map(|v| v.rem_euclid(STEP) * (Q / STEP));
    let row = |k| {
        let p = cached(seed, i, k);
        if fx == 0 {
            p
        } else {
            blend(p, cached(seed, i + 1, k), fx)
        }
    };
    let mut p = row(j);
    if fz != 0 {
        p = blend(p, row(j + 1), fz);
    }
    let spawn = ramp(x.abs().max((z - 10).abs()), 12, 76);
    p.offset = lerp(p.offset.max(5 * Q), p.offset, spawn);
    p.amplitude = mul(p.amplitude, spawn);
    p
}
pub fn height(seed: u64, x: i32, z: i32) -> i32 {
    Profile::build(parameters(seed, x, z), x, z, |p| {
        terrain_v4::lattice(seed, p)
    })
    .top
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn cache_aliases_cannot_cross_worlds_or_shift_lattice_seams() {
        for seed in [42, 0, u64::MAX, 42] {
            for (x, z) in [(-8192, 8192), (-1, 0), (0, 0), (8191, -8192)] {
                let expected = node(seed, 4 * x, 4 * z);
                for (other, i) in [(seed, x + 16), (seed ^ 1, x)] {
                    cached(other, i, z);
                    let p = cached(seed, x, z);
                    assert_eq!(
                        (
                            p.offset,
                            p.amplitude,
                            p.weirdness,
                            p.erosion,
                            p.continentalness
                        ),
                        (
                            expected.offset,
                            expected.amplitude,
                            expected.weirdness,
                            expected.erosion,
                            expected.continentalness
                        )
                    );
                }
            }
        }
    }

    #[test]
    fn headroom_quiet_plains_high_peaks_and_real_recesses() {
        let (mut quiet, mut peak, mut recess) = (false, false, false);
        for seed in [0, 42, 2026, u64::MAX] {
            // A 64-block grid misses all eight known recesses on these seeds.
            for z in (-4096..4096).step_by(16) {
                for x in (-4096..4096).step_by(16) {
                    let p = parameters(seed, x, z);
                    assert!((0..=12 * Q).contains(&p.amplitude));
                    let s = Profile::build(p, x, z, |v| terrain_v4::lattice(seed, v));
                    assert!((-55..177).contains(&s.top));
                    quiet |= p.amplitude == 0 && (5..20).contains(&s.top);
                    peak |= s.top >= 130;
                    recess |= (s.floor..s.top).any(|y| !s.solid(y));
                }
            }
        }
        assert!(
            quiet && peak && recess,
            "plain {quiet} peak {peak} recess {recess}"
        );
    }
}
