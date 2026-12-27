# Animation and 3D

Start from the output. Live interactions need responsive state, interruption and keyboard access. A film needs a repeatable timeline, a frame rate and a final frame. A scene needs units, a camera and a render target. Keep the existing engine. When choosing from scratch, use the least complex one that can reproduce the required movement.

- Web UI. Specify resting and interrupted states before choosing a transition. Prefer a native transition for a simple state. For coordinated sequences, use a scoped GSAP timeline or Motion with explicit cleanup. Test interrupted input, reduced motion and a second mount.
- Video. Use existing HyperFrames compositions or Remotion components when available. Derive state from time, resolve fonts and assets before capturing and bound each layer to its sequence. Compare a direct seek with continuous playback at two critical frames.
- 3D. Start with a gray proxy scene and visible scale reference. Confirm silhouette and ground contact. Choose lighting before tuning materials. Use fixed steps for physics and inspect a collision. Check the actual device for interaction latency, texture memory and mesh reuse. A working WebGL preview does not establish Blender project compatibility.
- Explanations and art. For a mathematical diagram verify one numerical case before animating. For procedural work use a repeatable seed and inspect individual frames at native size. Preserve real depth when the shot reveals new geometry.

Search by the concrete problem, such as “gsap scrolltrigger”, “r3f lighting”, “pixel fx” or “hyperframes”. When several layers compete, silence one and compare attention before adding another. Check motion in real time and inspect a still at the busiest instant.
