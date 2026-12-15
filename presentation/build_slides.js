// Builds presentation/slides.pptx for the final presentation (21 December).
//   NODE_PATH=<folder with pptxgenjs> node presentation/build_slides.js
// Numbers come from docs/experiments/README.md (D-41, D-45, D-48) and report/main.tex.
const path = require("path");
const pptxgen = require("pptxgenjs");
const APPLY = process.env.APPLY_THEME;      // path to apply_theme.js of the pptx skill; optional

const HERE = __dirname;
const IMG = (f) => path.join(HERE, "images", f);
const THEME = {
  name: "Mine Rescue",
  headFontFace: "Calibri",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1C1F24", lt1: "FFFFFF", dk2: "3A4048", lt2: "EEF0F2",
    accent1: "F2A20C", accent2: "0F6CBD", accent3: "D9480F", accent4: "2E8540", accent5: "6B7280", accent6: "9CA3AF",
    hlink: "0F6CBD", folHlink: "6B7280",
  },
};
const H = THEME.colors;

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9";          // 10 x 5.625 in
pres.title = "An Autonomous Search Robot for Underground Mines";
pres.author = "Yalın Özsoy, Yusuf Ekrem Yolcu, Hüseyin Kayra Timzan";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;

pres.defineSlideMaster({
  title: "DARK", background: { color: C.text1 },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.5, y: 1.4, w: 5.2, h: 1.6, fontSize: 36, bold: true,
    color: C.background1, valign: "bottom", align: "left", margin: 0 }, text: "" } }],
});
pres.defineSlideMaster({
  title: "CONTENT", background: { color: C.background1 },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9, h: 0.7, fontSize: 30, bold: true,
    color: C.text1, valign: "middle", align: "left", margin: 0 }, text: "" } }],
  slideNumber: { x: 9.2, y: 5.2, w: 0.4, h: 0.3, fontSize: 10, color: C.accent5 },
});

function text(slide, t, o) { slide.addText(t, Object.assign({ isTextBox: true, margin: 0, fontSize: 14, color: C.text1, valign: "top" }, o)); }
function dot(slide, n, x, y, name) {     // the motif: an amber circle with a number
  slide.addShape(pres.shapes.OVAL, { x, y, w: 0.5, h: 0.5, fill: { color: C.accent1 }, line: { color: C.accent1 }, objectName: name });
  text(slide, String(n), { x, y, w: 0.5, h: 0.5, fontSize: 16, bold: true, align: "center", valign: "middle", color: C.text1 });
}
function card(slide, x, y, w, h, name) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: C.background2 }, line: { color: C.background2 }, objectName: name });
}
function stat(slide, big, small, x, y, w, color, size) {
  text(slide, big, { x, y, w, h: 0.8, fontSize: size || 44, bold: true, color: color || C.text1, valign: "bottom" });
  text(slide, small, { x, y: y + 0.85, w, h: 0.6, fontSize: 13, color: C.text2 });
}

// 1 Title
pres.addSection({ title: "Opening" });
let s = pres.addSlide({ masterName: "DARK", sectionTitle: "Opening" });
s.addText("An Autonomous Search Robot for Underground Mines", { placeholder: "title" });
text(s, "Enters a mine with no map, finds the victims, comes back with a map", { x: 0.5, y: 3.15, w: 5.2, h: 0.7, fontSize: 16, color: C.accent1 });
text(s, "Yalın Özsoy · Yusuf Ekrem Yolcu · Hüseyin Kayra Timzan\nME48B Term Project · Boğaziçi University · December 2026",
  { x: 0.5, y: 4.4, w: 5.4, h: 0.7, fontSize: 12, color: C.accent6 });
s.addImage({ path: IMG("mission_map.png"), x: 6.1, y: 0.45, w: 3.5, h: 3.5 * 1449 / 1600, objectName: "map" });
text(s, "Map from one mission: path in blue, victims in orange", { x: 6.1, y: 3.75, w: 3.5, h: 0.4, fontSize: 10, color: C.accent6 });
s.addNotes("One wheeled robot goes into a mine after an accident, before people do. It has no map and no GPS. It explores, finds the trapped miners and drives back with a map that shows where they are. Everything is in simulation: ROS Noetic, Gazebo, a Clearpath Husky.");

// 2 Problem
pres.addSection({ title: "Problem and system" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Problem and system" });
s.addText("Five things the robot has to do on its own", { placeholder: "title" });
const jobs = [["Know where it is", "no GPS underground: wheels, IMU and LiDAR"], ["Decide where to go", "nobody drives it"],
  ["Avoid debris and people", "legs are below the LiDAR"], ["Find the victims", "in the dark, with its own light"], ["Come back", "with a map and a list of positions"]];
jobs.forEach(([a, b], i) => {
  const x = 0.5 + i * 1.84;
  card(s, x, 1.4, 1.64, 2.9, "job" + i);
  dot(s, i + 1, x + 0.15, 1.6, "jobdot" + i);
  text(s, a, { x: x + 0.15, y: 2.3, w: 1.36, h: 0.75, fontSize: 15, bold: true });
  text(s, b, { x: x + 0.15, y: 3.1, w: 1.36, h: 1.0, fontSize: 12, color: C.text2 });
});
text(s, "Measured by: victims found, position error, mission time, contacts with people", { x: 0.5, y: 4.6, w: 9, h: 0.4, fontSize: 14, color: C.text2 });
s.addNotes("Mine accidents like Soma and Amasra are the motivation. The robot has five jobs. We judge it by how many victims it finds, how accurately it places them, how long it takes, and whether it touches anybody.");

// 3 Robot
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Problem and system" });
s.addText("What the robot carries", { placeholder: "title" });
const sensors = [["Main LiDAR", "0.44 m above the floor, 270°, 12 mm noise as in the data sheet"], ["Low laser", "0.17 m, on the bumper: sees legs and low rocks"],
  ["Camera and light", "640×480, 60°; the mine is dark"], ["IMU and wheel encoders", "fused by an extended Kalman filter"]];
sensors.forEach(([a, b], i) => {
  dot(s, i + 1, 0.5, 1.3 + i * 0.85, "sdot" + i);
  text(s, a, { x: 1.15, y: 1.28 + i * 0.85, w: 3.9, h: 0.3, fontSize: 15, bold: true });
  text(s, b, { x: 1.15, y: 1.58 + i * 0.85, w: 3.9, h: 0.4, fontSize: 12, color: C.text2 });
});
s.addImage({ path: IMG("victim.jpg"), x: 5.4, y: 1.25, w: 4.1, h: 4.1 * 360 / 480, objectName: "victim", rounding: false });
text(s, "A victim as the robot's camera saw it. The box carries AprilTags that give the position and an ID.",
  { x: 5.4, y: 4.4, w: 4.1, h: 0.6, fontSize: 11, color: C.text2 });
s.addNotes("Clearpath Husky. Two lasers: the main LiDAR and a low one we added after the robot drove onto legs. A camera with a spot light. Each victim sits next to a box with four tags; a tag gives the box centre and a number, so nobody is counted twice.");

// 4 Software
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Problem and system" });
s.addText("Standard parts, and three of our own", { placeholder: "title" });
card(s, 0.5, 1.3, 4.3, 3.6, "std");
text(s, "From ROS", { x: 0.75, y: 1.5, w: 3.8, h: 0.4, fontSize: 18, bold: true, color: C.text2 });
text(s, [
  { text: "gmapping: map and position (SLAM)", options: { bullet: true, breakLine: true } },
  { text: "robot_localization: EKF of wheels and IMU", options: { bullet: true, breakLine: true } },
  { text: "move_base: path planning and driving", options: { bullet: true, breakLine: true } },
  { text: "apriltag_ros: reads the tags", options: { bullet: true } }],
  { x: 0.75, y: 2.05, w: 3.8, h: 2.6, fontSize: 15, paraSpaceAfter: 8 });
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 5.2, y: 1.3, w: 4.3, h: 3.6, rectRadius: 0.08, fill: { color: C.text1 }, line: { color: C.text1 }, objectName: "ours" });
text(s, "Ours", { x: 5.45, y: 1.5, w: 3.8, h: 0.4, fontSize: 18, bold: true, color: C.accent1 });
[["Explorer", "chooses where to look next, for the camera"], ["Mission manager", "explore, return, report; gets the robot unstuck"],
 ["Victim localizer", "averages tag sightings, close views count more"]].forEach(([a, b], i) => {
  text(s, a, { x: 5.45, y: 2.05 + i * 0.9, w: 3.8, h: 0.3, fontSize: 15, bold: true, color: C.background1 });
  text(s, b, { x: 5.45, y: 2.37 + i * 0.9, w: 3.8, h: 0.4, fontSize: 12, color: C.accent6 });
});
s.addNotes("We did not rewrite SLAM or path planning. The work is in what decides where the robot goes, what it does when it is stuck, and how a victim's position is estimated.");

// 5 Key idea
pres.addSection({ title: "Method" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Method" });
s.addText("Plan for the camera, not for the LiDAR", { placeholder: "title" });
text(s, "The LiDAR maps 15 m around the robot. The camera looks only ahead and reads tags up to about 7 m. A map that looks finished can still hide people.",
  { x: 0.5, y: 1.2, w: 9, h: 0.7, fontSize: 15, color: C.text2 });
card(s, 0.5, 2.1, 4.3, 2.1, "lite");
stat(s, "10.6 %", "of sitting places never in the image\nexplore_lite (ready-made, LiDAR frontiers)", 0.8, 2.25, 3.8, C.accent3);
card(s, 5.2, 2.1, 4.3, 2.1, "own");
stat(s, "0.2 %", "of sitting places never in the image\nour explorer (new floor for the camera)", 5.5, 2.25, 3.8, C.accent4);
text(s, "Same mine, actual paths of 11 missions, 300 random places along the walls (D-41). The price: 1298 s instead of 748 s per mission.",
  { x: 0.5, y: 4.45, w: 9, h: 0.4, fontSize: 11, color: C.accent5 });
s.addNotes("The main idea. Goals are scored by the new floor the camera will see, divided by an exponential of the path length (González-Baños and Latombe). Before going home the robot also looks at every wall the camera has not seen, because victims sit against walls. With the ready-made explorer about one person in ten would never have been in the image.");

// 6 Recovery
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Method" });
s.addText("Most failures were small geometric details", { placeholder: "title" });
[["Legs below the LiDAR", "The robot drove onto sitting people. A second laser at 0.17 m now keeps it off their legs."],
 ["Old obstacles pile up", "Odometry drift smears old leg traces around the robot until it cannot move. It backs up, then clears the costmaps."],
 ["Backing up blind", "Nothing looks behind the robot. It now checks the SLAM map first and drives forward if there is no room behind."]]
  .forEach(([a, b], i) => {
    const x = 0.5 + i * 3.07;
    card(s, x, 1.35, 2.87, 3.4, "fail" + i);
    dot(s, i + 1, x + 0.2, 1.55, "faildot" + i);
    text(s, a, { x: x + 0.2, y: 2.25, w: 2.47, h: 0.7, fontSize: 16, bold: true });
    text(s, b, { x: x + 0.2, y: 3.0, w: 2.47, h: 1.6, fontSize: 13, color: C.text2 });
  });
s.addNotes("These cost us more time than the planner. Every rule here came from a run that went wrong and was looked at in the logs.");

// 7 World
pres.addSection({ title: "Results" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Results" });
s.addText("Test world: a piece of a real cave model", { placeholder: "title" });
s.addImage({ path: IMG("mission_map.png"), x: 0.5, y: 1.15, w: 4.3, h: 4.3 * 1449 / 1600, objectName: "map2" });
[["524 m²", "about 39 × 35 m, one loop, four junctions, dead ends"], ["Dark", "only the robot's own light"], ["5 victims", "placed at random along the walls; a seed decides where"]]
  .forEach(([a, b], i) => {
    text(s, a, { x: 5.3, y: 1.3 + i * 1.2, w: 4.2, h: 0.5, fontSize: 24, bold: true, color: C.text1 });
    text(s, b, { x: 5.3, y: 1.8 + i * 1.2, w: 4.2, h: 0.5, fontSize: 13, color: C.text2 });
  });
s.addNotes("From the subterranean world of Koval et al., with rock falls closing the cut tunnels. The map is the robot's own, from a mission of the final evaluation: 1661 s, 396 m.");

// 8 Final evaluation
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Results" });
s.addText("Final evaluation: 20 new placements, 100 victims", { placeholder: "title" });
[["20/20", "missions back at the entrance\n(needed 19)"], ["100/100", "victims found, none wrong\n(needed 100)"],
 ["0.11 m", "mean position error\n(allowed 0.30 m)"], ["0", "missions touching a person\n(allowed 1)"]].forEach(([a, b], i) => {
  const x = 0.5 + i * 2.3;
  card(s, x, 1.3, 2.1, 2.3, "res" + i);
  stat(s, a, b, x + 0.2, 1.4, 1.8, i < 2 ? C.accent4 : C.text1, 34);
});
text(s, "Pass criteria written down before the run. No intervention, every started mission counts. Mean mission 1997 s, 457 m.",
  { x: 0.5, y: 3.9, w: 9, h: 0.4, fontSize: 14, color: C.text2 });
text(s, "This was the second attempt.", { x: 0.5, y: 4.4, w: 9, h: 0.4, fontSize: 14, bold: true, color: C.accent3 });
s.addNotes("We fixed the code and wrote the pass criteria first, so that we could not choose them after seeing the results. The criteria are ours, not the course's. The second attempt passed every one.");

// 9 First attempt
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Results" });
s.addText("The first attempt failed in one mission", { placeholder: "title" });
const steps = [["Stuck at a wall", "after 665 s"], ["Clears its maps", "the wall behind looks free"], ["Backs up 1 m", "into the wall"], ["No path from inside", "1732 s on the spot"], ["Fix, new placements", "20/20, 100/100"]];
steps.forEach(([a, b], i) => {
  const x = 0.5 + i * 1.84;
  dot(s, i + 1, x, 1.45, "stepdot" + i);
  if (i < steps.length - 1) s.addShape(pres.shapes.LINE, { x: x + 0.6, y: 1.7, w: 1.14, h: 0, line: { color: C.accent6, width: 1.5 }, objectName: "arrow" + i });
  text(s, a, { x, y: 2.15, w: 1.7, h: 0.6, fontSize: 15, bold: true, color: i === 4 ? C.accent4 : C.text1 });
  text(s, b, { x, y: 2.8, w: 1.7, h: 0.5, fontSize: 12, color: C.text2 });
});
card(s, 0.5, 3.6, 9, 1.2, "first");
text(s, "First attempt: 19/20 back, 99/100 victims, 0.10 m. One of 40 missions failed, and that one was a recovery move, not the planner.",
  { x: 0.75, y: 3.75, w: 8.5, h: 0.9, fontSize: 15, valign: "middle" });
s.addNotes("We report the failed attempt too. Cause: after clearing its costmaps the robot trusted a free-looking cell behind it. Fix: check the SLAM map, whose walls are never cleared; go forward if there is no room behind; count repeated planning failures as stuck.");

// 10 Limits
pres.addSection({ title: "Closing" });
s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "Closing" });
s.addText("What it cannot do yet", { placeholder: "title" });
[["Ramps", "A 2D LiDAR takes a slope for a wall. The robot climbs 15°, but its map breaks from 5°. Three lasers at different heights now tell slope from wall; after the hump the position still slides 1-4 m."],
 ["Driving backwards", "With a rear laser all 4 missions came back with 20/20, but took 13 % longer on average. Not used."],
 ["Real people", "Tags make detection easy. Everything here is simulation."]].forEach(([a, b], i) => {
  dot(s, i + 1, 0.5, 1.3 + i * 1.2, "ldot" + i);
  text(s, a, { x: 1.2, y: 1.28 + i * 1.2, w: 8.3, h: 0.35, fontSize: 16, bold: true });
  text(s, b, { x: 1.2, y: 1.63 + i * 1.2, w: 8.3, h: 0.75, fontSize: 13, color: C.text2 });
});
s.addNotes("The final world has no ramps, on purpose: a 2D map cannot represent them. A 3D LiDAR is the natural next step. These experiments are not part of the evaluated robot.");

// 11 Demo / end
s = pres.addSlide({ masterName: "DARK", sectionTitle: "Closing" });
s.addText("Demo: one mission, 25 times faster (79 s)", { placeholder: "title" });
text(s, "Left: the map the robot is building. Right: its camera.\nCode, settings and logs of every run: github.com/EkremYlc/me48b-project",
  { x: 0.5, y: 3.15, w: 5.3, h: 1.0, fontSize: 12, color: C.accent6 });
s.addImage({ path: IMG("video_frame.jpg"), x: 5.9, y: 1.4, w: 3.7, h: 3.7 * 1080 / 1920, objectName: "frame" });
s.addNotes("Play gorev_kisa_25x.mp4 here (79 s; full length 33 min in gorev_uzun_gercek_hiz.mp4). Then questions.");

(async () => {
  const out = path.join(HERE, "slides.pptx");
  await pres.writeFile({ fileName: out });
  if (APPLY) await require(APPLY).applyTheme(out, THEME);
  console.log("written", out);
})();
