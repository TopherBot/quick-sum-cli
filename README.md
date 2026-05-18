# quick-sum-cli

A minimal CLI tool that adds numbers passed as arguments.

## Installation

```bash
# Clone the repository
git clone https://github.com/yourname/quick-sum-cli.git
cd quick-sum-cli
# (Optional) make it executable globally
chmod +x sum.py
sudo cp sum.py /usr/local/bin/quick-sum
```

## Usage

```bash
# Direct invocation
python3 sum.py 1 2 3 4.5
#=> 10.5

# If installed globally as `quick-sum`
quick-sum 10 20 30
#=> 60
```

## Features
- No external dependencies – just the Python standard library
- Accepts integers, floats, and scientific notation
- Returns the sum to `stdout`
- Exit code `0` on success, `1` on parsing error

## License
MIT – see the repository for details.
