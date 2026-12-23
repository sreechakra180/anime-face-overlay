# Demo script: Character Face Overlay

Video: [watch the video](https://sreechakra180.github.io/project-videos/anime-face-overlay/) (2:36, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | A mask that follows you | Put a flat picture on a face, and it looks wrong as soon as the head turns. |
| 0:04 | A mask that follows you | This program places a drawn character on your face, and moves, turns and scales it with you. |
| 0:10 | What it can do | These are the main features. Follows position, turn and size. Uses only four face points. |
| 0:17 | What it can do | Also: works with your own picture. Test without a camera. |
| 0:21 | Architecture | Media Pipe finds the points of the face in each picture. |
| 0:25 | Architecture | Four of them are enough to find the best position. |
| 0:28 | Architecture | Then the character is drawn on top. |
| 0:30 | One run, step by step | Here is one run, step by step. Read a frame. Find four face points. |
| 0:37 | One run, step by step | Then: fit the picture. Blend it into the frame. |
| 0:41 | How the code is organised | The code has 3 main parts: main program, placement and test. |
| 0:45 | How the code is organised | The best place to start reading is the first one. Its job: live version with camera. |
| 0:51 | Four points | The outer corners of the eyes, and the corners of the mouth. The same points are marked on the character. |
| 0:57 | Four points | The best fit finds one shift, one turn, and one size for all four. |
| 1:02 | Drawing it | The picture and its mask are moved in the same way. |
| 1:05 | Drawing it | Then each pixel comes from the camera, or from the character. |
| 1:09 | A test without a camera | There is no camera here, so I tested it with drawn faces: straight, turned, and small. |
| 1:15 | A test without a camera | The largest error is about six pixels. A drawn face has other proportions, so zero is not possible. |
| 1:22 | The result | Above, the drawn faces. Below, the character follows the turn, and the size. |
| 1:28 | Where the edge comes from | The picture has no transparent background. So every very light pixel is cut away. |
| 1:34 | Where the edge comes from | That also removes light places inside the character, like the white of the eyes. A picture with real transparency solves it. |
| 1:41 | Design choices | Why is it built this way? A best fit of four points is stable. |
| 1:45 | Design choices | Another choice: one placement function for test and live use. |
| 1:50 | Size and tools | It is built with Python, MediaPipe and OpenCV. |
| 1:53 | Size and tools | In total, it has about 418 lines of code in 9 files. There are no automated tests yet. |
| 2:00 | What a reviewer should know | It uses each picture alone. A little smoothing over time would stop the shaking. |
| 2:05 | What a reviewer should know | If you turn your head to the side, a flat picture cannot follow. That needs a three D model. |
| 2:11 | What a reviewer should know | The character belongs to its owner, so do not publish it. |
| 2:15 | What a reviewer should know | There are no automated tests, but the demo prints an error in pixels. That makes a good test. |
| 2:21 | Run it yourself | To run it yourself, there are three commands. You find them in the README. |
| 2:26 | Run it yourself | Its status today: completed, placement tested, camera not tested. |
| 2:31 | Closing card | Next: a transparent picture, and a test with a real face. |

<!-- detailed-video:end -->
