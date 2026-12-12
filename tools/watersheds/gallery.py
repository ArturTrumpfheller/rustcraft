# SPDX-License-Identifier: MIT OR Apache-2.0
"""Batch the production gallery in a disposable export, keeping Bevy alive."""

import sys
from pathlib import Path


def generate(dest):
    text = Path("client/examples/terrain_gallery.rs").read_text()
    start = text.index("fn main()")
    stop = text.index("    let mut app", start)
    text = (
        text[:start].replace(
            "struct Scene {", "struct Scene {\n    index:usize, radius:i32, name:String,"
        )
        + r"""
fn view(index: usize) -> Option<Scene> {
    let csv=std::fs::read_to_string(std::env::args().nth(1).unwrap()).unwrap();
    let row:Vec<_>=csv.lines().nth(index+1)?.split(',').collect();
    let x = row[2].parse().unwrap();
    let z = row[3].parse().unwrap();
    Some(Scene { index, name:row[0].to_owned(),radius:row[8].parse().unwrap(),
        seed:row[1].parse().unwrap(),x,z,yaw:0.,
        version:std::env::args().nth(2).unwrap().parse().unwrap(),
        overview:false, vertical:false, deep:false, cave_torches:false,
        eye:Some(Vec3::new(x as f32,row[4].parse().unwrap(),z as f32)),
        direction:Some(Vec3::new(row[5].parse().unwrap(),row[6].parse().unwrap(),row[7].parse().unwrap())) })
}
fn main(){
    let scene=view(0).unwrap();
"""
        + text[stop:]
    )
    text = text.replace(
        ".add_systems(Startup, setup)",
        ".add_systems(PreUpdate, setup.run_if(resource_changed::<Scene>))",
    )
    start = text.index("    let radius = std::env")
    stop = text.index("    let origin", start)
    text = text[:start] + """    let radius=scene.radius;
    assert!((1..=10).contains(&radius));
    for e in &old {commands.entity(e).despawn();}
""" + text[stop:]
    text = text.replace(
        "fn setup(", "fn setup(old: Query<Entity,Or<(With<Mesh3d>,With<Camera3d>)>>,"
    )
    text = text.replace('std::env::args().any(|a| a == "--wide-survey-fog")', "radius>4")
    start = text.index("fn capture(")
    stop = text.index("        commands\n            .spawn", start)
    text = text[:start] + """
fn capture(mut commands:Commands,scene:Res<Scene>,mut frame:Local<usize>) {
    if scene.is_changed(){*frame=0;}
    *frame+=1;
    if *frame==if scene.index==0 {95}else{14} {
        let next=scene.index+1;
        let path=format!("{}/{}-{}.ppm",std::env::args().nth(3).unwrap(),scene.name,scene.version);
""" + text[stop:]
    text = text.replace(
        "commands.write_message(AppExit::Success);",
        """if let Some(scene)=view(next) {
        commands.insert_resource(scene);
    } else { commands.write_message(AppExit::Success); }""",
    )
    text = text.replace(
        'let mut file = std::fs::File::create(&path).expect("screenshot destination");',
        "let mut file = std::io::BufWriter::new(std::fs::File::create(&path).unwrap());",
    )
    dest.write_text(text)


if __name__ == "__main__":
    generate(Path(sys.argv[1]))
