---
project: pollen-panic
title: "Pollen Panic"
order: 0
description: "Pollen Panic is Pac-Man in a garden. You are a butterfly collecting pollen, the ghosts are bees, and flowers let you chase them back."
---

<figure class="narrow">
  <img src="/assets/img/pollen-panic/maze.webp" width="608" height="672" alt="The maze in Pollen Panic, with leaf walls, yellow pollen, purple flowers, bees in the middle and a red butterfly.">
</figure>

## Play it

You need a Java JDK. Version 17 or 21 is a good choice.

```bash
git clone https://github.com/zekuuu/Pacman-Java.git
cd Pacman-Java
javac -d bin src/*.java
```

Then start it. On Windows:

```bat
java -cp "bin;src" App
```

On macOS or Linux:

```bash
java -cp "bin:src" App
```

`src` is there because the pictures are in it. In VS Code or IntelliJ, open the folder and run `src/App.java`.

## Controls

Move with the arrow keys. The restart button starts a new game.

- Pollen gives points.
- A flower lets you catch the bees for a short time.
- Each bee comes back on its own after you catch it.

## The game closes at once on Linux

Linux cares about capital letters in file names, and the code asks for `wall.PNG` while the file is `wall.png`. Rename it:

```bash
mv src/assets/wall.png src/assets/wall.PNG
```

## The team

Zean Kurt Balboa, Zhanchary Concepcion, Ray Ardee Gaano, Jossanah Ellaine Peji, who drew every sprite, and Clarence Villa. It was the final requirement for Computer Programming II (DCIT 23) at Cavite State University.
