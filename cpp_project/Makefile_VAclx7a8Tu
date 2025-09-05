# Makefile for C++ project

# Compiler and flags
CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -g
INCLUDES = -I./include

# Directories
SRCDIR = src
BUILDDIR = build
INCLUDEDIR = include

# Source files
SOURCES = $(wildcard $(SRCDIR)/*.cpp)
OBJECTS = $(SOURCES:$(SRCDIR)/%.cpp=$(BUILDDIR)/%.o)

# Main object and test object
MAIN_OBJ = $(BUILDDIR)/main.o
TEST_OBJ = $(BUILDDIR)/test.o

# Target executable
TARGET = $(BUILDDIR)/main
TEST_TARGET = $(BUILDDIR)/test

# Default target
all: build

# Build target
build: $(TARGET)

# Link the main executable
$(TARGET): $(OBJECTS) | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -o $@ $(filter-out $(TEST_OBJ), $^)

# Compile source files to object files
$(BUILDDIR)/%.o: $(SRCDIR)/%.cpp | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) $(INCLUDES) -c $< -o $@

# Test target
test: $(TEST_TARGET)
	./$(TEST_TARGET)

# Link the test executable
$(TEST_TARGET): $(OBJECTS) | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -o $@ $(filter-out $(MAIN_OBJ), $^)

# Create build directory
$(BUILDDIR):
	mkdir -p $(BUILDDIR)

# Clean target
clean:
	rm -rf $(BUILDDIR)/*

# Phony targets
.PHONY: all build test clean