# Makefile for C++ project

# Compiler and flags
CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -g
LDLIBS = 

# Directories
SRCDIR = src
INCDIR = include
BUILDDIR = build
TESTDIR = tests

# Source files
SOURCES = $(wildcard $(SRCDIR)/*.cpp)
OBJECTS = $(SOURCES:$(SRCDIR)/%.cpp=$(BUILDDIR)/%.o)

# Test files
TEST_SOURCES = $(wildcard $(TESTDIR)/*.cpp)
TEST_EXECUTABLES = $(TEST_SOURCES:$(TESTDIR)/%.cpp=$(BUILDDIR)/%)

# Target executable name
TARGET = $(BUILDDIR)/main

# Default target
all: $(TARGET)

# Create build directory
$(BUILDDIR):
	mkdir -p $(BUILDDIR)

# Build the main executable
$(TARGET): $(OBJECTS) | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -o $@ $^ $(LDLIBS)

# Compile source files to object files
$(BUILDDIR)/%.o: $(SRCDIR)/%.cpp | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -I$(INCDIR) -c -o $@ $<

# Test target
test: $(TEST_EXECUTABLES)
	@echo "Running tests..."
	@for test_exe in $(TEST_EXECUTABLES); do \
		if [ -f "$$test_exe" ]; then \
			echo "Running $$test_exe..."; \
			./$$test_exe || exit 1; \
		fi \
	done
	@echo "All tests passed!"

# Compile test files
$(BUILDDIR)/%: $(TESTDIR)/%.cpp $(filter-out $(BUILDDIR)/main.o,$(OBJECTS)) | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -I$(INCDIR) -o $@ $^ $(LDLIBS)

# Clean target
clean:
	rm -rf $(BUILDDIR)
	@echo "Cleaned build directory"

# Phony targets
.PHONY: all clean test