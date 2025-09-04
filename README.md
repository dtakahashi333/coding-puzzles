# coding-puzzles

## Use conda-forge

Set **conda** to use the <code>conda-forge</code>.

```bash
conda config --add channels conda-forge
```

Give <code>conda-forge</code> higher priority by setting strict channel priority.

```bash
conda config --set channel_priority strict
```

Then remove the <code>defaults</code> channel. You can re-add it anytime later if needed.

```bash
conda config --remove channels defaults
```

Make sure <code>conda-forge</code> is the only active channel.

```bash
conda config --show channels
```