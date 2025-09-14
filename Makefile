# Makefile for C++ Project

# Compiler and flags
CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -g
LDFLAGS = 

# Directories
SRCDIR = src
INCDIR = include
BUILDDIR = build
TESTDIR = tests

# Default target
.PHONY: all
all: build

# Build target - compiles the main application
.PHONY: build
build:
	@echo "Building project..."
	@mkdir -p $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -I$(INCDIR) $(SRCDIR)/*.cpp -o $(BUILDDIR)/main $(LDFLAGS)
	@echo "Build completed."

# Test target - compiles and runs tests
.PHONY: test
test:
	@echo "Building and running tests..."
	@mkdir -p $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -I$(INCDIR) $(TESTDIR)/*.cpp -o $(BUILDDIR)/tests $(LDFLAGS)
	@echo "Running tests..."
	./$(BUILDDIR)/tests
	@echo "Tests completed."

# Clean target - removes build artifacts
.PHONY: clean
clean:
	@echo "Cleaning build artifacts..."
	@rm -rf $(BUILDDIR)
	@echo "Clean completed."

# Help target - displays usage information
.PHONY: help
help:
	@echo "Makefile targets:"
	@echo "  all     - Build the project (default)"
	@echo "  build   - Build the project"
	@echo "  test    - Build and run tests"
	@echo "  clean   - Remove build artifacts"
	@echo "  help    - Display this help message"