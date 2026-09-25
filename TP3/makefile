SCRIPT_NAME = tp3.py
EXECUTABLE_NAME = tp3.out

# Alvo padrão, executado com o comando 'make'.
# Cria o executável 'tp3.out' exigido pela correção.
all: $(EXECUTABLE_NAME)

$(EXECUTABLE_NAME): $(SCRIPT_NAME)
	@echo "#!/bin/bash" > $(EXECUTABLE_NAME)
	@echo "python3 $(SCRIPT_NAME)" >> $(EXECUTABLE_NAME)
	@chmod +x $(EXECUTABLE_NAME)

# Alvo para limpar o arquivo gerado.
clean:
	rm -f $(EXECUTABLE_NAME)

.PHONY: all clean