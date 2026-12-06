FATORES_PARA_KG = {
    "kg": 1.0,
    "g": 0.001,
    "t": 1000.0,
    "mg": 1e-6,
    "lb": 0.45359237,
    "oz": 0.028349523125,
}

NOMES_UNIDADES = {
    "kg": "Quilograma",
    "g": "Grama",
    "t": "Tonelada",
    "mg": "Miligrama",
    "lb": "Libra",
    "oz": "Onça",
}


def exibir_menu() -> None:

    print("\n" + "=" * 40)
    print("      CONVERSOR DE MASSAS")
    print("=" * 40)
    print("Unidades disponíveis:")
    for sigla, nome in NOMES_UNIDADES.items():
        print(f"  [{sigla}] - {nome}")
    print("-" * 40)


def obter_unidade(mensagem: str) -> str:

    while True:
        unidade = input(mensagem).strip().lower()
        if unidade in FATORES_PARA_KG:
            return unidade
        print(f"Erro: '{unidade}' não é uma unidade válida. Tente novamente.")


def obter_valor() -> float:

    while True:
        entrada = input("Digite o valor da massa: ").strip().replace(",", ".")
        try:
            valor = float(entrada)
            if valor < 0:
                print("Erro: A massa não pode ser negativa. Tente novamente.")
                continue
            return valor
        except ValueError:
            print("Erro: Digite um número válido (ex: 10, 2.5, 1500).")


def converter_massa(valor: float, origem: str, destino: str) -> float:

    valor_em_kg = valor * FATORES_PARA_KG[origem]
    resultado = valor_em_kg / FATORES_PARA_KG[destino]
    return resultado


def formatar_resultado(numero: float) -> str:

    if numero == 0:
        return "0"
    if abs(numero) < 0.0001 or abs(numero) >= 1_000_000_000:
        return f"{numero:.6e}"
    return f"{numero:.6f}".rstrip("0").rstrip(".")


def main() -> None:

    while True:
        exibir_menu()

        origem = obter_unidade("Converter DE (ex: kg): ")
        destino = obter_unidade("Converter PARA (ex: lb): ")
        valor = obter_valor()

        resultado = converter_massa(valor, origem, destino)

        print("\n>>> RESULTADO:")
        print(
            f"    {formatar_resultado(valor)} {origem} ({NOMES_UNIDADES[origem]}) "
            f"= {formatar_resultado(resultado)} {destino} ({NOMES_UNIDADES[destino]})"
        )

        continuar = input("\nDeseja fazer outra conversão? (s/n): ").strip().lower()
        if continuar != "s":
            print("\nEncerrando o conversor de massas. Até mais!")
            break


if __name__ == "__main__":
    main()