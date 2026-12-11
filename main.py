import os
ENTRY = (
    "Brown 500g Italian sausages 8 min; roast at 200°C 20 min with 300g red grapes + 1 tbsp balsamic, till grapes burst into a glossy, wine-dark sauce."
)

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
