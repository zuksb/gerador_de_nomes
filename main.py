import sqlite3
from pathlib import Path


while True:
    user_input = input("Se voce deseja gerar um nome, digite 'gerar', caso queira sair, digite 'sair': ").lower().strip()
    if user_input == "sair":
        print('Até logo, tenha um ótimo dia!')
        break
    elif user_input == "gerar":
        while True:
            nome_composto_input = input("Deseja um nome composto? (sim/não): ").lower().strip()
            if nome_composto_input in ("sim", "não", "nao"):
                nome_composto = nome_composto_input == "sim"
                break
            print("Responda 'sim' ou 'não'.")

        while True:
            try:
                quantidade_particulas = int(input("Quantas partículas deseja pegar? "))
            except ValueError:
                print("Digite uma quantidade inteira válida.")
                continue

            if quantidade_particulas > 0:
                break

            print("A quantidade deve ser maior que zero.")

        project_dir = Path(__file__).resolve().parent
        schema_path = project_dir / "bd.sql"
        database_path = project_dir / "nomes.db"

        connection = sqlite3.connect(database_path)
        try:
            connection.executescript(schema_path.read_text(encoding="utf-8"))
            selecoes = connection.execute(
                "SELECT particula, significado FROM particulas ORDER BY RANDOM() LIMIT ?",
                (quantidade_particulas,),
            ).fetchall()
        finally:
            connection.close()

        if len(selecoes) < quantidade_particulas:
            print(
                f"O banco tem apenas {len(selecoes)} partículas; "
                f"não é possível selecionar {quantidade_particulas} sem repetir."
            )
            continue

        particulas_selecionadas = [selecao[0] for selecao in selecoes]
        significados_selecionados = [selecao[1] for selecao in selecoes]

        if nome_composto:
            nome_gerado = " ".join(
                particula.capitalize() for particula in particulas_selecionadas
            )
        else:
            nome_gerado = "".join(particulas_selecionadas).capitalize()
        print(f"Nome gerado: {nome_gerado}")
        print("Significados das partículas:")
        for particula, significado in zip(particulas_selecionadas, significados_selecionados):
            print(f"- {particula}: {significado}")
    else:
        print("Opção inválida. Por favor, digite 'gerar' ou 'sair'.")