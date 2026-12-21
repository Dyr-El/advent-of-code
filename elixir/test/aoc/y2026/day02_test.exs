defmodule Aoc.Y2026.Day02Test do
  use ExUnit.Case, async: true

  alias Aoc.Y2026.Day02

  @ex1_path Path.expand("../../../../fixtures/2026/day02/ex1.txt", __DIR__)
  @ex2_path Path.expand("../../../../fixtures/2026/day02/ex2.txt", __DIR__)
  @ex3_path Path.expand("../../../../fixtures/2026/day02/ex3.txt", __DIR__)
  @ex4_path Path.expand("../../../../fixtures/2026/day02/ex4.txt", __DIR__)
  @ex5_path Path.expand("../../../../fixtures/2026/day02/ex5.txt", __DIR__)
  @ex6_path Path.expand("../../../../fixtures/2026/day02/ex6.txt", __DIR__)
  @ex7_path Path.expand("../../../../fixtures/2026/day02/ex7.txt", __DIR__)
  @ex8_path Path.expand("../../../../fixtures/2026/day02/ex8.txt", __DIR__)

  test "part 1 example 1" do
    assert Day02.part1(File.read!(@ex1_path)) == 16
  end

  test "part 1 example 2" do
    assert Day02.part1(File.read!(@ex2_path)) == 11
  end

  test "part 1 example 3" do
    assert Day02.part1(File.read!(@ex3_path)) == 30
  end

  test "part 1 example 4" do
    assert Day02.part1(File.read!(@ex4_path)) == 35
  end

  test "part 2 example 5" do
    assert Day02.part2(File.read!(@ex5_path)) == 32
  end

  test "part 2 example 6" do
    assert Day02.part2(File.read!(@ex6_path)) == 33
  end

  test "part 2 example 7" do
    assert Day02.part2(File.read!(@ex7_path)) == 55
  end

  test "part 2 example 8" do
    assert Day02.part2(File.read!(@ex8_path)) == 103
  end
end
