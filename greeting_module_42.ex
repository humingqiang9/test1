defmodule GreetingModule42 do
  @moduledoc """
  A simple Elixir module that provides a greeting function.
  """

  @doc """
  Returns a greeting message for the given name.
  
  ## Parameters
  - name: A string representing the name of the person to greet
  
  ## Examples
      iex> GreetingModule42.greet("Alice")
      "Hello, Alice! Welcome to Elixir!"
      
      iex> GreetingModule42.greet("Bob")
      "Hello, Bob! Welcome to Elixir!"
  """
  def greet(name) do
    "Hello, #{name}! Welcome to Elixir!"
  end
  
  @doc """
  Returns a general greeting message.
  
  ## Examples
      iex> GreetingModule42.greet_world()
      "Hello, World! Welcome to Elixir!"
  """
  def greet_world() do
    greet("World")
  end
end