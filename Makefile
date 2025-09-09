# Makefile for C++ project

# Compiler and flags
CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -g
INCLUDES = -Iinclude
LIBS = 

# Directories
SRCDIR = src
TESTDIR = tests
BUILDDIR = build
TARGET = $(BUILDDIR)/main
TESTTARGET = $(BUILDDIR)/test_hello

# Source files
SOURCES = $(wildcard $(SRCDIR)/*.cpp)
TESTSOURCES = $(wildcard $(TESTDIR)/*.cpp)
OBJECTS = $(SOURCES:$(SRCDIR)/%.cpp=$(BUILDDIR)/%.o)
TESTOBJECTS = $(TESTSOURCES:$(TESTDIR)/%.cpp=$(BUILDDIR)/%.o)
DEPS = $(OBJECTS:.o=.d) $(TESTOBJECTS:.o=.d)

# Default target
all: $(TARGET)

# Create build directory
$(BUILDDIR):
	mkdir -p $(BUILDDIR)

# Build main executable
$(TARGET): $(OBJECTS) | $(BUILDDIR)
	$(CXX) $(OBJECTS) -o $@ $(LIBS)

# Build test executable
$(TESTTARGET): $(TESTOBJECTS) $(filter-out $(BUILDDIR)/main.o, $(OBJECTS)) | $(BUILDDIR)
	$(CXX) $(filter-out $(BUILDDIR)/main.o, $(OBJECTS)) $(BUILDDIR)/test_hello.o -o $@ $(LIBS)

# Compile source files
$(BUILDDIR)/%.o: $(SRCDIR)/%.cpp
	@mkdir -p $(BUILDDIR)
	$(CXX) $(CXXFLAGS) $(INCLUDES) -MMD -MP -c $< -o $@

# Compile test files
$(BUILDDIR)/%.o: $(TESTDIR)/%.cpp
	@mkdir -p $(BUILDDIR)
	$(CXX) $(CXXFLAGS) $(INCLUDES) -MMD -MP -c $< -o $@

# Build target
build: $(TARGET)

# Test target
test: $(TESTTARGET)
	./$(TESTTARGET)

# Clean target
clean:
	rm -rf $(BUILDDIR)

# Include dependencies
-include $(DEPS)

.PHONY: all build test clean