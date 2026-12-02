import os

RECIPE = 'No-mixer loaf: one bowl, one fork, zero guesswork.\n1 lb (454 g) each: flour; butter, melted; caster sugar; eggs (9); very ripe bananas, fork-mashed. Plus 2 tsp soda, 1 tsp baking powder, 1 tsp salt, 2 tsp vanilla.\n1 Heat oven 170C/340F. Line a 2 lb loaf tin with paper.\n2 Mash bananas 1 min, leaving a few lumps.\n3 Whisk melted butter and sugar 1 min, then eggs and vanilla 1 min.\n4 Stir in banana, then flour, soda, powder, salt; stop when no dry flour shows, about 20 sec.\n5 Bake 55-60 min. Done when a skewer comes out clean and the top springs back. Cool 10 min, lift out. Soft damp crumb, golden top, banana in every bite.\nVariations: (1) Swirl in 100 g Nutella before baking. (2) Add 150 g blueberries and zest of 1 lemon.\nTips: (1) Moist crumb: melted butter coats flour, so stop at the first streak-free spoonful. (2) Even rise: middle shelf, door shut 40 min; cold air sinks the centre. (3) Banana flavour: use black-freckled bananas; pale ones bake bland.'

def main():
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    print(RECIPE)

if __name__ == "__main__":
    main()
