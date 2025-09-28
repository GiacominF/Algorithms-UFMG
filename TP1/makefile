SCRIPT_NAME = tp1.py
EXECUTABLE_NAME = tp1
TEST_FILE = Entrada_2.txt

all: $(EXECUTABLE_NAME)

$(EXECUTABLE_NAME): $(SCRIPT_NAME)
	@echo "#!/bin/bash" > $(EXECUTABLE_NAME)
	@echo "python3 $(SCRIPT_NAME) \"\$$@\"" >> $(EXECUTABLE_NAME)
	@chmod +x $(EXECUTABLE_NAME)

run: all
	./$(EXECUTABLE_NAME) < $(TEST_FILE)

clean:
	rm -f $(EXECUTABLE_NAME)

.PHONY: all run clean