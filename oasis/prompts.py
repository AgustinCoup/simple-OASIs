SYSTEM = ("Eres un asistente de ingeniería de software que ayuda a refinar aserciones (oráculos) de "
          "programas. No puedes ejecutar código: razona leyéndolo y traza a mano el programa y la "
          "aserción con cuidado. Tu respuesta es solo código o la palabra NINGUNO: sin introducciones, "
          "sin explicaciones y sin conclusiones.")


def context(program: str, assertion: str) -> str:
    return f"Programa:\n```\n{program}\n```\n\nAserción:\n```\n{assertion}\n```\n"


def answer_format(what: str) -> str:
    return ("\nFormato de la respuesta (obligatorio):\n"
            f"- Si encontraste {what}: responde únicamente un bloque de código con él. Nada de texto antes ni "
            "después del bloque.\n"
            "- Si tras un análisis razonable no encontraste ninguno: responde únicamente la palabra NINGUNO.")


def fp_prompt(program: str, assertion: str) -> str:
    return (context(program, assertion) +
            "\nLa aserción podría ser demasiado fuerte (falso positivo): rechazar comportamientos "
            "correctos del programa. Genera UN SOLO TEST EJECUTABLE para el programa (en su mismo lenguaje, con "
            "el framework habitual, por ejemplo JUnit para Java o pytest para Python) que haga FALLAR la aserción. "
            "Reglas:\n"
            "- El test debe invocar el programa y comprobar la aserción sobre el resultado, y debe FALLAR cuando la "
            "aserción se viola (usa assertTrue/assert sobre la aserción; no uses assertFalse para invertirla).\n"
            "- Usa solo entradas válidas: respeta los invariantes del programa y usa constructores o métodos que "
            "realmente existan.\n"
            "- Una postcondición describe solo los retornos normales: un test que falla porque el método lanza una "
            "excepción en lugar de retornar no cuenta.\n"
            "- Antes de responder, traza el programa con esa entrada y confirma que la aserción da falso.\n" +
            answer_format("un test así"))


def fn_prompt(program: str, assertion: str) -> str:
    return (context(program, assertion) +
            "\nLa aserción podría ser demasiado débil (falso negativo): dejar pasar comportamientos "
            "incorrectos. Genera UN SOLO MUTANTE que la aserción NO pueda matar. Reglas:\n"
            "- El mutante debe cambiar SOLO el método (o el código que ese método ejecuta directamente) al que se "
            "refiere la aserción. No propongas mutantes de otros métodos, aunque sean bugs reales: la aserción "
            "solo describe este método.\n"
            "- Cambio pequeño y plausible que altere la semántica. No debe ser equivalente al original: comprueba "
            "con una entrada que el resultado realmente cambia.\n"
            "- Esa entrada debe ser válida (respeta los invariantes del programa) y ejercitar el cambio: "
            "verifica, con el constructor o método exacto que usarías, que ese camino ejecuta la línea mutada.\n"
            "- La aserción debe cumplirse en el mutante con TODA entrada válida, no solo con esa.\n"
            "- El código del mutante es SOLO el método mutado, completo (no repitas la clase entera).\n" +
            answer_format("un mutante así"))
