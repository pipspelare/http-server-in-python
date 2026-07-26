const BACKGROUND = "#000000"
const FOREGROUND = "#B95F71"

console.log(game)
game.width = 900
game.height = 900
const ctx = game.getContext("2d")
console.log(ctx)
function clear() {
	ctx.fillStyle = BACKGROUND 
	ctx.fillRect(0, 0, game.width, game.height)
}

function point({x, y}) {
	const s = 20;
	ctx.fillStyle = FOREGROUND 
	ctx.fillRect(x - s/2, y - s/2, s, s)
}

function screen(p) {
	return {
		x: (p.x + 1)/2*game.width,
		y: (1 - (p.y + 1)/2)*game.height,
	}
}

function project({x, y, z}) {
	return {
		x: x/z,
		y: y/z,
	}

}

const FPS = 60;
let dz = 1.5;
let angle = 0;


function translateZ({x, y, z}) {
	return {x, y ,z: z + dz }
}

function rotateXZ({x, y, z}, angle) {
    const t = (angle * 0.001) % (Math.PI * 2);
    const jumpHeight = 0.33 * Math.sin(t);
    const infiniteRotation = t;
    const c = Math.cos(infiniteRotation);
    const s = Math.sin(infiniteRotation);
    const axisDrag = 0.3 * Math.sin(t);

    return {
	x: x * c - z * s + (y*s/20)**6 + y*c**2 / 20,
	y: y/1.8 + (jumpHeight*s+s/3 + jumpHeight*c+c/2) / 2.3 + axisDrag/x*c/60 + x*Math.sin(infiniteRotation*2)/3 - x*Math.cos(infiniteRotation*2)/5.5,
        z: (x * s + axisDrag/4),
    };
}

function line(p1, p2) {
	ctx.strokeStyle = FOREGROUND
	ctx.lineWidth = 1;
	ctx.beginPath();
	ctx.moveTo(p1.x, p1.y);
	ctx.lineTo(p2.x, p2.y);
	ctx.stroke();
}

const vertisez = [
  // 0-11: Head (volumetric capsule)
  {x:-0.40,y:0.05,z:0.08}, {x:-0.40,y:0.05,z:-0.08}, {x:-0.40,y:-0.05,z:0.08}, {x:-0.40,y:-0.05,z:-0.08},
  {x:-0.25,y:0.10,z:0.12}, {x:-0.25,y:0.10,z:-0.12}, {x:-0.25,y:-0.10,z:0.12}, {x:-0.25,y:-0.10,z:-0.12},
  {x:-0.32,y:0.15,z:0.10}, {x:-0.32,y:0.15,z:-0.10}, {x:-0.32,y:-0.15,z:0.10}, {x:-0.32,y:-0.15,z:-0.10},

  // 12-23: Antennae (4 segments each side, curved)
  {x:-0.35,y:0.20,z:0.15}, {x:-0.45,y:0.25,z:0.12}, {x:-0.55,y:0.28,z:0.10}, {x:-0.65,y:0.30,z:0.08},
  {x:-0.35,y:-0.20,z:0.15}, {x:-0.45,y:-0.25,z:0.12}, {x:-0.55,y:-0.28,z:0.10}, {x:-0.65,y:-0.30,z:0.08},
  {x:-0.35,y:0.18,z:-0.15}, {x:-0.45,y:0.23,z:-0.12}, {x:-0.55,y:0.26,z:-0.10}, {x:-0.65,y:0.28,z:-0.08},

  // 24-39: Thorax (3 segments, thick rounded)
  {x:-0.10,y:0.18,z:0.15}, {x:-0.10,y:0.18,z:-0.15}, {x:-0.10,y:-0.18,z:0.15}, {x:-0.10,y:-0.18,z:-0.15},
  {x:0.05,y:0.22,z:0.18}, {x:0.05,y:0.22,z:-0.18}, {x:0.05,y:-0.22,z:0.18}, {x:0.05,y:-0.22,z:-0.18},
  {x:0.20,y:0.20,z:0.16}, {x:0.20,y:0.20,z:-0.16}, {x:0.20,y:-0.20,z:0.16}, {x:0.20,y:-0.20,z:-0.16},
  {x:0.00,y:0.25,z:0.12}, {x:0.00,y:0.25,z:-0.12}, {x:0.00,y:-0.25,z:0.12}, {x:0.00,y:-0.25,z:-0.12},

  // 40-55: Abdomen (6 tapered segments)
  {x:0.30,y:0.18,z:0.14}, {x:0.30,y:0.18,z:-0.14}, {x:0.30,y:-0.18,z:0.14}, {x:0.30,y:-0.18,z:-0.14},
  {x:0.45,y:0.16,z:0.12}, {x:0.45,y:0.16,z:-0.12}, {x:0.45,y:-0.16,z:0.12}, {x:0.45,y:-0.16,z:-0.12},
  {x:0.60,y:0.14,z:0.10}, {x:0.60,y:0.14,z:-0.10}, {x:0.60,y:-0.14,z:0.10}, {x:0.60,y:-0.14,z:-0.10},
  {x:0.72,y:0.08,z:0.06}, {x:0.72,y:0.08,z:-0.06}, {x:0.72,y:-0.08,z:0.06}, {x:0.72,y:-0.08,z:-0.06},

  // 56-79: Legs (6 legs × 4 joints each)
  // Front right: 56-59
  {x:0.00,y:-0.10,z:0.20}, {x:0.10,y:-0.25,z:0.25}, {x:0.05,y:-0.40,z:0.15}, {x:-0.05,y:-0.55,z:0.05},
  // Front left: 60-63
  {x:0.00,y:-0.10,z:-0.20}, {x:0.10,y:-0.25,z:-0.25}, {x:0.05,y:-0.40,z:-0.15}, {x:-0.05,y:-0.55,z:-0.05},
  // Middle right: 64-67
  {x:0.10,y:-0.12,z:0.22}, {x:0.25,y:-0.30,z:0.28}, {x:0.20,y:-0.45,z:0.18}, {x:0.15,y:-0.60,z:0.08},
  // Middle left: 68-71
  {x:0.10,y:-0.12,z:-0.22}, {x:0.25,y:-0.30,z:-0.28}, {x:0.20,y:-0.45,z:-0.18}, {x:0.15,y:-0.60,z:-0.08},
  // Rear right: 72-75
  {x:0.15,y:-0.15,z:0.18}, {x:0.35,y:-0.35,z:0.22}, {x:0.35,y:-0.50,z:0.12}, {x:0.30,y:-0.65,z:0.02},
  // Rear left: 76-79
  {x:0.15,y:-0.15,z:-0.18}, {x:0.35,y:-0.35,z:-0.22}, {x:0.35,y:-0.50,z:-0.12}, {x:0.30,y:-0.65,z:-0.02}
]

const faces = [
  // Head contours + volume
  [0,1],[1,3],[3,2],[2,0],[4,5],[5,7],[7,6],[6,4],[0,4],[1,5],[2,6],[3,7],
  [8,9],[9,11],[11,10],[10,8],[4,8],[5,9],[6,10],[7,11],

  // Antennae chains
  [8,12],[12,13],[13,14],[14,15],[10,16],[16,17],[17,18],[18,19],

  // Thorax segments + volume
  [20,21],[21,23],[23,22],[22,20],[24,25],[25,27],[27,26],[26,24],[28,29],[29,31],[31,30],[30,28],
  [20,24],[21,25],[22,26],[23,27],[24,28],[25,29],[26,30],[27,31],
  [32,33],[33,35],[35,34],[34,32], // leg hubs

  // Abdomen segments
  [36,37],[37,39],[39,38],[38,36],[40,41],[41,43],[43,42],[42,40],[44,45],[45,47],[47,46],[46,44],
  [48,49],[49,51],[51,50],[50,48],[28,36],[29,37],[30,38],[31,39],
  [40,44],[41,45],[42,46],[43,47],[44,48],[45,49],[46,50],[47,51],

  // Wings (simple folded)
  [24,20],[25,21],[26,22],[27,23],

  // Legs (coxa->tip chains + joints)
  [32,56],[56,57],[57,58],[58,59],[56,58],[57,59], // front right
  [33,60],[60,61],[61,62],[62,63],[60,62],[61,63], // front left
  [32,64],[64,65],[65,66],[66,67],[64,66],[65,67], // middle right
  [33,68],[68,69],[69,70],[70,71],[68,70],[69,71], // middle left
  [34,72],[72,73],[73,74],[74,75],[72,74],[73,75], // rear right
  [35,76],[76,77],[77,78],[78,79],[76,78],[77,79], // rear left

  // Body connections head-thorax-abdomen
  [4,20],[5,21],[6,22],[7,23],[28,36]
]

function frame() {
	const dt = 1/FPS;
	angle += 142.5;
	clear()
	for (const f of faces) {
		for (let i = 0; i < f.length; ++i) {
			const a = vertisez[f[i]];
			const b = vertisez[f[(i+1) % f.length]];
			line(screen(project(translateZ(rotateXZ(a, angle), dz))),
			     screen(project(translateZ(rotateXZ(b, angle), dz))))
		}
	}
	setTimeout(frame, 1000/FPS);

}

setTimeout(frame, 1000/FPS);
