# Demo script: Character Face Overlay

Video: [watch the video](https://sreechakra180.github.io/project-videos/anime-face-overlay/) (2:57, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | The background is gone. So is some shirt. | To cut out this drawn character, the program deletes every very light pixel. The shirt was white, so now it has holes. |
| 0:08 | A mask that follows you | Put a flat picture on a face, and it looks wrong as soon as the head turns. |
| 0:12 | A mask that follows you | This program places a drawn character on your face, and moves, turns and scales it with you. |
| 0:18 | What it can do | These are the main features. Follows position, turn and size. Uses only four face points. |
| 0:26 | What it can do | Also: works with your own picture. Test without a camera. |
| 0:31 | Architecture | Media Pipe finds the points of the face in each picture. |
| 0:35 | Architecture | Four of them are enough to find the best position. |
| 0:38 | Architecture | Then the character is drawn on top. |
| 0:41 | One run, step by step | Here is one run, step by step. Read a frame. Find four face points. |
| 0:48 | One run, step by step | Then: fit the picture. Blend it into the frame. |
| 0:53 | How the code is organised | The code has 3 main parts: main program, placement and test. |
| 0:58 | How the code is organised | The best place to start reading is the first one. Its job: live version with camera. |
| 1:04 | Four points | The outer corners of the eyes, and the corners of the mouth. The same points are marked on the character. |
| 1:11 | Four points | The best fit finds one shift, one turn, and one size for all four. |
| 1:16 | Drawing it | The picture and its mask are moved in the same way. |
| 1:19 | Drawing it | Then each pixel comes from the camera, or from the character. |
| 1:23 | A test without a camera | There is no camera here, so I tested it with drawn faces: straight, turned, and small. |
| 1:29 | A test without a camera | The largest error is about six pixels. A drawn face has other proportions, so zero is not possible. |
| 1:37 | The result | Above, the drawn faces. Below, the character follows the turn, and the size. |
| 1:43 | Where the edge comes from | The picture has no transparent background. So every very light pixel is cut away. |
| 1:49 | Where the edge comes from | That also removes light places inside the character, like the white shirt. A picture with real transparency solves it. |
| 1:57 | Design choices | Why is it built this way? A best fit of four points is stable. |
| 2:02 | Design choices | Another choice: one placement function for test and live use. |
| 2:07 | Size and tools | It is built with Python, MediaPipe and OpenCV. |
| 2:11 | Size and tools | In total, it has about 418 lines of code in 9 files. There are no automated tests yet. |
| 2:19 | What a reviewer should know | It uses each picture alone. A little smoothing over time would stop the shaking. |
| 2:24 | What a reviewer should know | If you turn your head to the side, a flat picture cannot follow. That needs a three D model. |
| 2:31 | What a reviewer should know | The character belongs to its owner, so do not publish it. |
| 2:34 | What a reviewer should know | There are no automated tests, but the demo prints an error in pixels. That makes a good test. |
| 2:41 | Run it yourself | To run it yourself, there are three commands. You find them in the README. |
| 2:47 | Run it yourself | Its status today: completed, placement tested, camera not tested. |
| 2:52 | Closing card | Next: a transparent picture, and a test with a real face. |

<!-- detailed-video:end -->
