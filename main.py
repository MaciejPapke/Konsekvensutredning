from word.create_filled_word_file import create_filled_word_file
from analyses.run_analyses import run_analyses
from state.init_state import init_state


def main():
  state = init_state()
  # run_analyses(state)
  create_filled_word_file(state)


if __name__ == "__main__":
  main()
