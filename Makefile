NAME      := npuzzle
PYTHON    := python3
SRC       := main.py
INPUT     ?=

.PHONY: all run clean fclean re


all:
	@$(PYTHON) -m py_compile $(SRC)
	@echo "-> OK. Run with : make run INPUT='path/to/the/puzzle'"

run:
	@$(PYTHON) -B $(SRC) $(INPUT)

clean:
	@rm -f $(NAME)
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete 2>/dev/null || true

fclean: clean

re: fclean all