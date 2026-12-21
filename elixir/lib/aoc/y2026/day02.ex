defmodule Aoc.Y2026.Day02 do
  @spec part1(String.t()) :: integer()
  def part1(raw) do
    pos_map = %{"r" => 0, "o" => 1, "y" => 2, "g" => 3, "b" => 4, "v" => 5}
    stripped = raw |> String.trim()
    Enum.zip(stripped |> String.codepoints,
             "r" <> stripped |> String.codepoints)
    |> Enum.map(fn {a, b} -> Integer.mod(pos_map[a] - pos_map[b] - 1, 6) + 1 end)
    |> Enum.sum()
  end

  @spec part2(String.t()) :: integer()
  def part2(raw) do
      stripped = raw |> String.trim()
      pos_map = %{"r" => 0, "o" => 1, "y" => 2, "g" => 3, "b" => 4, "v" => 5}
      sort_map = %{"r" => 0, "v" => 1, "b" => 2, "g" => 3, "y" => 4, "o" => 5}
      optimal_order = Enum.sort_by(stripped |> String.codepoints, fn a -> sort_map[a] end)
      Enum.zip(optimal_order,
               ["r" | optimal_order])
      |> Enum.map(fn {a, b} -> Integer.mod(pos_map[a] - pos_map[b] - 1, 6) + 1 end)
      |> Enum.sum()
  end
end
