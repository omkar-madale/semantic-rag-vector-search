from app.query_expander import MockGenerativeModel


def test_query_expansion():

    model = MockGenerativeModel()

    expanded_query = model.generate_content(
        "How does the system handle peak load?"
    )

    assert "autoscaling" in expanded_query

    assert "load balancing" in expanded_query