defmodule Greeter do
  @moduledoc """
  A simple module that provides greeting functionality.
  """

  @doc """
  Returns a greeting for the given name.
  
  ## Parameters
  - name: A string representing the name to greet
  
  ## Examples
      iex> Greeter.greet("World")
      "Hello, World!"
      
      iex> Greeter.greet("Alice")
      "Hello, Alice!"
  """
  def greet(name) do
    "Hello, #{name}!"
  end
  
  @doc """
  Returns a greeting for everyone.
  
  ## Examples
      iex> Greeter.greet_everyone()
      "Hello, everyone!"
  """
  def greet_everyone do
    "Hello, everyone!"
  end
end