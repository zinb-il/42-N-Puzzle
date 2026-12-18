NAME   := npuzzle
PYTHON := python3
SRCS   := main.py $(wildcard src/*.py)
ARGS   ?=

.PHONY: all run test demo clean fclean re

all: $(NAME)


$(NAME): $(SRCS)
	@$(PYTHON) -m py_compile $(SRCS)
	@printf '#!/bin/sh\ncd "$$(dirname "$$0")" && exec $(PYTHON) -B main.py "$$@"\n' > $(NAME)
	@chmod +x $(NAME)
	@echo "-> OK. Usage: ./$(NAME) maps/valid/3x3.txt -H linear   (or: make run ARGS='...')"

run: all
	@./$(NAME) $(ARGS)


# test: all
# 	@fail=0; \
# 	for f in maps/valid/*.txt; do \
# 		./$(NAME) $$f >/dev/null 2>&1 && echo "ok   $$f" || { echo "FAIL $$f (should be accepted)"; fail=1; }; \
# 	done; \
# 	for f in maps/invalid/*.txt; do \
# 		./$(NAME) $$f >/dev/null 2>&1 && { echo "FAIL $$f (should be rejected)"; fail=1; } || echo "ok   $$f"; \
# 	done; \
# 	exit $$fail


test: all
	@echo "=== VALID MAPS ==="
	@fail=0; \
	for f in maps/valid/*.txt; do \
		if ./$(NAME) "$$f" -q >/dev/null 2>&1; then \
			echo "✅ $$f"; \
		else \
			echo "❌ $$f"; \
			fail=1; \
		fi; \
	done; \
	exit $$fail
	@echo "=== INVALID MAPS ==="
	@fail=0; \
	for f in maps/invalid/*.txt; do \
		if ./$(NAME) "$$f" >/dev/null 2>&1; then \
			echo "❌ $$f"; \
			fail=1; \
		else \
			echo "✅ $$f"; \
		fi; \
	done; \
	exit $$fail
	@echo "=== UNIT TESTS ==="
	@$(PYTHON) -B -m unittest discover -s tests -v


demo: all
	./$(NAME) maps/valid/3x3.txt -q
	./$(NAME) maps/valid/3x3_unsolvable.txt
	./$(NAME) -s 4 -k 40 --seed 1 -H linear -q
	./$(NAME) -s 5 -k 30 --seed 2 -q
	./$(NAME) maps/valid/3x3.txt -m uniform -q
	./$(NAME) maps/valid/3x3.txt -m greedy -q

diffc: all
	./$(NAME) -s 4 -k 40 --seed 1 -H linear
# 	./$(NAME) -s 5 -k 30 --seed 2
# 	./$(NAME) -s 17 -k 12 --seed 1
	
clean:
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete 2>/dev/null || true

fclean: clean
	@rm -f $(NAME)

re: fclean all
