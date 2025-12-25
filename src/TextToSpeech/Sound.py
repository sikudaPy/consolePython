import pyglet

music = pyglet.resource.media('geeks.mp3')
music.play()

pyglet.app.run()