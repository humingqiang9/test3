defmodule ListReverser do
  @moduledoc """
  A module containing functions to reverse lists in Elixir.
  """

  @doc """
  Reverses a list using recursion.
  
  ## Examples
  
      iex> ListReverser.reverse([1, 2, 3, 4])
      [4, 3, 2, 1]
      
      iex> ListReverser.reverse([])
      []
      
      iex> ListReverser.reverse([:a, :b, :c])
      [:c, :b, :a]
  """
  def reverse(list) do
    reverse_recursive(list, [])
  end

  # Private helper function that does the actual recursion
  defp reverse_recursive([], acc), do: acc
  defp reverse_recursive([head | tail], acc) do
    reverse_recursive(tail, [head | acc])
  end

  @doc """
  Reverses a list using Elixir's built-in Enum.reverse/1 function.
  
  ## Examples
  
      iex> ListReverser.reverse_builtin([1, 2, 3, 4])
      [4, 3, 2, 1]
  """
  def reverse_builtin(list) do
    Enum.reverse(list)
  end
end