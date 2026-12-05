from main import app


def test_each_table_has_crud_routes() -> None:
    expected_resources = {
        "cargos",
        "clientes",
        "compras",
        "fornecedores",
        "itens",
        "precos_venda",
        "usuarios",
        "vendas",
    }
    openapi = app.openapi()

    for resource in expected_resources:
        collection_path = f"/api/{resource}"
        record_paths = [
            path
            for path in openapi["paths"]
            if path.startswith(f"{collection_path}/{{")
        ]
        assert set(openapi["paths"][collection_path]) == {"get", "post"}
        assert len(record_paths) == 1
        record_path = record_paths[0]
        assert set(openapi["paths"][record_path]) == {
            "delete",
            "get",
            "put",
        }
