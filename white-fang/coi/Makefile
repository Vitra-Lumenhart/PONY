CFLAGS ?= -O2 -std=c11 -Wall -Wextra -Werror
coi: coi.c
	$(CC) $(CFLAGS) -o $@ $<
.PHONY: test
test: coi
	python3 test.py
