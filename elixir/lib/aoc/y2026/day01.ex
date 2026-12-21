defmodule Aoc.Y2026.Day01 do
  @spec part1(String.t()) :: integer()
  def part1(raw) do
    Enum.map(String.split(raw), &String.to_integer/1)
    |> Enum.frequencies()
    |> Enum.sort_by(fn {_, count} -> count end, :desc)
    |> Enum.take(3)
    |> Enum.map(fn {value, _count} -> value end)
    |> Enum.reduce(&*/2)
  end

  @spec part2(String.t()) :: integer()
  def part2(raw) do
    Enum.map(String.split(raw), &String.to_integer/1)
    |> Enum.frequencies()
    |> Enum.sort_by(fn {_, count} -> count end, :asc)
    |> Enum.take(3)
    |> Enum.map(fn {value, _count} -> value end)
    |> Enum.reduce(&*/2)
  end
end
