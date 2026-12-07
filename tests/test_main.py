import main


def test_fibonacci_menu_returns_to_main(monkeypatch, capsys):
    inputs = iter(["1", "1", "10", "0", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.main()

    output = capsys.readouterr().out

    assert "Числа Фибоначчи" in output
    assert "Завершение программы." in output
    assert "Результат: 55" in output


def test_sorting_menu(monkeypatch, capsys):
    inputs = iter(["2", "2", "5 2 8 1", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.main()

    output = capsys.readouterr().out

    assert "Отсортированный список: [1, 2, 5, 8]" in output
    assert "Завершение программы." in output


def test_stack_menu(monkeypatch, capsys):
    inputs = iter(["3", "1", "apple", "4", "3", "2", "0", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.main()

    output = capsys.readouterr().out

    assert "Элемент добавлен." in output
    assert "Количество элементов: 1" in output
    assert "Верхний элемент: apple" in output
    assert "Удалённый элемент: apple" in output


def test_benchmark_menu(monkeypatch, capsys):
    results = [{"algorithm": "Merge Sort", "size": 100}]

    saved = {}

    def fake_save(results, filename):
        saved["results"] = results
        saved["filename"] = filename

    monkeypatch.setattr(main, "run_benchmark", lambda: results)
    monkeypatch.setattr(main, "save_results_to_csv", fake_save)
    inputs = iter(["4", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.main()

    output = capsys.readouterr().out

    assert "Benchmark завершён." in output
    assert "Количество измерений: 1" in output

    assert saved["results"] == results
    assert saved["filename"] == "benchmark_results.csv"


def test_invalid_main_menu_choice(monkeypatch, capsys):
    inputs = iter(["abc", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.main()

    output = capsys.readouterr().out

    assert "Некорректный выбор." in output
    assert "Завершение программы." in output


def test_fibonacci_menu_recursive(monkeypatch, capsys):
    inputs = iter(["2", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.fibonacci_menu()

    output = capsys.readouterr().out

    assert "Результат: 55" in output


def test_fibonacci_menu_invalid_choice(monkeypatch, capsys):
    inputs = iter(["abc"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.fibonacci_menu()

    output = capsys.readouterr().out

    assert "Некорректный выбор." in output


def test_fibonacci_menu_invalid_number(monkeypatch, capsys):
    inputs = iter(["1", "abc"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.fibonacci_menu()

    output = capsys.readouterr().out

    assert "Ошибка:" in output


def test_sorting_menu_invalid_choice(monkeypatch, capsys):
    inputs = iter(["abc"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.sorting_menu()

    output = capsys.readouterr().out

    assert "Некорректный выбор." in output


def test_sorting_menu_empty_input(monkeypatch, capsys):
    inputs = iter(["1", "   "])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.sorting_menu()

    output = capsys.readouterr().out

    assert "Список пуст." in output


def test_sorting_menu_invalid_numbers(monkeypatch, capsys):
    inputs = iter(["1", "1 2 abc"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.sorting_menu()

    output = capsys.readouterr().out

    assert "Ошибка: введите корректные числа." in output


def test_stack_menu_invalid_choice(monkeypatch, capsys):
    inputs = iter(["3", "abc", "0", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.main()

    output = capsys.readouterr().out

    assert "Некорректный выбор." in output


def test_stack_menu_empty_pop_and_peek(monkeypatch, capsys):
    inputs = iter(["3", "2", "3", "0", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.main()

    output = capsys.readouterr().out

    assert output.count("Ошибка: Стек пуст") == 2