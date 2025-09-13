# Makefile for C++ project

# Compiler and flags
CXX = g++
CXXFLAGS = -Wall -Wextra -std=c++17 -Iinclude
DEBUGFLAGS = -g -DDEBUG

# Directories
SRCDIR = src
INCDIR = include
BUILDDIR = build

# Source files
SOURCES = $(wildcard $(SRCDIR)/*.cpp)
OBJECTS = $(SOURCES:$(SRCDIR)/%.cpp=$(BUILDDIR)/%.o)

# Test files
TEST_SRC = $(SRCDIR)/test.cpp
TEST_OBJ = $(BUILDDIR)/test.o
APP_OBJECTS = $(filter-out $(TEST_OBJ), $(OBJECTS))

# Executables
TARGET = $(BUILDDIR)/main
TEST_TARGET = $(BUILDDIR)/test

# Default target
all: $(TARGET)

# Build the main application
$(TARGET): $(APP_OBJECTS) | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) $^ -o $@

# Build the test executable
test: $(TEST_TARGET)

$(TEST_TARGET): $(TEST_OBJ) $(filter-out $(BUILDDIR)/main.o, $(APP_OBJECTS)) | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) $^ -o $@
	./$@

# Compile source files to object files
$(BUILDDIR)/%.o: $(SRCDIR)/%.cpp | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -c $< -o $@

# Create build directory
$(BUILDDIR):
	mkdir -p $(BUILDDIR)

# Clean build artifacts
clean:
	rm -rf $(BUILDDIR)

# Debug build
debug: CXXFLAGS += $(DEBUGFLAGS)
debug: clean $(TARGET)

.PHONY: all test clean debug