---
project: bubble-sort-dashboard
title: "Bubble sort dashboard"
order: 0
description: "A table of stocks that sorts itself in front of you. Every comparison and swap is shown, at the speed you choose."
---

## Run it

You need a Java JDK.

```bash
git clone https://github.com/zekuuu/PromptEngineering-DCIT25.git
cd PromptEngineering-DCIT25
javac -d bin -sourcepath src src/Main.java
java -cp bin Main
```

## What you see

- **Yellow rows** are the two being compared.
- **The blue cell** is the value they are compared by.
- **Moving rows** are being swapped.

Sort by price, quantity or price change. The slider sets the speed, and the counters show how many comparisons and swaps it took.

Bubble sort is slow on long lists. In the worst case it takes about n² steps, and only n when the list is already sorted. That is why it is good for learning and not for real data.

## Add your own sorting method

1. Make a class in `src/sorting` that extends `Sorter`, as `BubbleSort.java` does.
2. Use it in `src/gui/StockDashboard.java`.

To sort by something new, add a class in `src/comparators`. The full explanation is in [DOCUMENTATION.md](https://github.com/zekuuu/PromptEngineering-DCIT25/blob/main/DOCUMENTATION.md). It was made for DCIT 25.
