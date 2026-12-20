from moviepy import VideoFileClip

video = VideoFileClip("my_video.mp4").subclipped(00, 5)
video.write_gif("output1.gif", fps=10)
video.close()





