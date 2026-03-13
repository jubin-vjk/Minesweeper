import sys

from game import init_game as play


try:
    play()
except Exception as e:
    sys.exit(1)
