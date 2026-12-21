defmodule Aoc.Y2026.Day01Test do
  use ExUnit.Case, async: true

  alias Aoc.Y2026.Day01

  @example_path Path.expand("../../../../fixtures/2026/day01/example.txt", __DIR__)

  test "part 1 example" do
    assert Day01.part1(File.read!(@example_path)) == 186_276
  end

  test "part 2 example" do
    assert Day01.part2(File.read!(@example_path)) == 193_050
  end
end
