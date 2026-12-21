defmodule Mix.Tasks.Aoc.Run do
  use Mix.Task

  @shortdoc "Runs an Advent of Code solution with local input"
  @moduledoc """
  Runs one or both parts using local UTF-8 input.

      mix aoc.run YEAR DAY [--part 1|2|both] [--input PATH]

  The default input is the repository's `inputs/YYYY/dayDD.txt`.
  Relative override paths are resolved from the current directory.
  """

  @part_functions %{"1" => [part1: 1], "2" => [part2: 2], "both" => [part1: 1, part2: 2]}

  @impl Mix.Task
  def run(args) do
    {options, dates, invalid} = OptionParser.parse(args, strict: [part: :string, input: :string])
    {year, day} = parse_date(dates, invalid)

    parts =
      Map.get(@part_functions, Keyword.get(options, :part, "both")) ||
        Mix.raise("--part must be 1, 2, or both")

    Mix.Task.run("app.start")

    day_name = String.pad_leading(Integer.to_string(day), 2, "0")
    module_name = "Elixir.Aoc.Y#{year}.Day#{day_name}"
    solution = Enum.find(Application.spec(:aoc, :modules), &(Atom.to_string(&1) == module_name))

    unless solution && Code.ensure_loaded?(solution) do
      Mix.raise("No solution module for #{year} day #{day}.")
    end

    path = Keyword.get(options, :input) || default_input(year, day_name)
    raw = read_input(path)
    results = Enum.map(parts, fn {function, part} -> run_part(solution, function, part, raw) end)

    if :unimplemented in results do
      Mix.raise("One or more selected parts are unimplemented.")
    end
  end

  defp parse_date([year, day], []) do
    with {year, ""} when year in 2015..9999 <- Integer.parse(year),
         {day, ""} when day in 1..25 <- Integer.parse(day) do
      {year, day}
    else
      _ -> Mix.raise("Year must be between 2015 and 9999 and day must be between 1 and 25.")
    end
  end

  defp parse_date(_, _) do
    Mix.raise("Usage: mix aoc.run YEAR DAY [--part 1|2|both] [--input PATH]")
  end

  defp default_input(year, day_name) do
    project_dir = Mix.Project.project_file() |> Path.dirname()
    Path.expand("../inputs/#{year}/day#{day_name}.txt", project_dir)
  end

  defp read_input(path) do
    case File.read(path) do
      {:ok, raw} ->
        if String.valid?(raw), do: raw, else: Mix.raise("Input #{path} is not valid UTF-8.")

      {:error, reason} ->
        Mix.raise("Could not read input #{path}: #{:file.format_error(reason)}")
    end
  end

  defp run_part(solution, function, part, raw) do
    if function_exported?(solution, function, 1) do
      case :timer.tc(solution, function, [raw]) do
        {_, :not_implemented} ->
          unimplemented(part)

        {microseconds, answer} ->
          elapsed = :erlang.float_to_binary(microseconds / 1000, decimals: 3)
          Mix.shell().info("Part #{part} (#{elapsed} ms): #{answer}")
          :ok
      end
    else
      unimplemented(part)
    end
  end

  defp unimplemented(part) do
    Mix.shell().error("Part #{part}: not implemented.")
    :unimplemented
  end
end
