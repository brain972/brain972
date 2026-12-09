#!/usr/bin/env python3
"""Builds assets/demo-data.js (EN) and assets/demo-data-fr.js (FR) for the interactive demo.
The quick answer is copied verbatim from a real two-turn run (tests/results/round3/demo/NN-turn1.md);
the clause panels are a clause-by-clause rearrangement, slightly shortened, of the same run's full
analysis (NN-turn2.md). Every quotation is checked against the contract text. Run from the repo root."""
import json, re, sys
def clauses(path):
    out = {}
    for m in re.finditer(r"^\*\*(\d+)\. ([^*]+?)\.\*\* (.+)$", open(path, encoding="utf-8").read(), re.M):
        out[int(m.group(1))] = (m.group(2), m.group(3))
    return out
def norm(s): return re.sub(r"\s+", " ", s.replace("’", "'").replace("“", '"').replace("”", '"')).strip().lower()
NA = "—"
EN = {
 1: ("green", "Service", NA, "No concerning point identified in this clause during this reading.", NA, NA, "Art. 1"),
 2: ("red", "Trial converts to 12 months", "the trial automatically converts into an annual paid membership",
     "The 30-day trial becomes a paid plan unless cancelled 48 hours before it ends. With Art. 5 only a registered letter counts, so the real deadline is about day 28 of 30, and a posted letter takes time. The contract does not say whether the letter must be sent or received by then.",
     "Miss it and you are locked in for 12 × 14.99 = 179.88.",
     "The Member may cancel the trial online or by email at any time before the first payment, and receives a reminder 5 days before it.", "Arts. 2 and 5"),
 3: ("red", "Renewal at an open price", "thereafter the then-current standard price applies",
     "After 12 months the price is never stated, and it can change at any time (Art. 6). Each year you are locked in for another 12 months at a price you did not know when you signed.",
     "The cost of year 2 cannot be calculated, and there is no cap.",
     "The renewal price is stated in this contract. Any change applies only after 60 days' written notice to the Member, who may then cancel free of charge.", "Arts. 3, 4 and 6"),
 4: ("red", "Renewal at an open price", "renews automatically for a further 12 months",
     "Automatic 12-month renewals. Non-renewal needs notice at least 30 days before a renewal date that is not defined, and with Art. 5 that notice must be a registered letter.",
     "Each missed 30-day deadline means another 12 months of payments.", NA, "Arts. 3, 4 and 6"),
 5: ("red", "No early exit, letter only", "does not stop the monthly payments due until the end of the current term",
     "Cancellation is by registered letter only, and payments continue to the end of the term. Email or an account page do not seem to count.",
     "Stop after 4 months and you still owe the 8 remaining months: 8 × 14.99 = 119.92.",
     "The Member may cancel at any time by email or in the account page, effective at the end of the current month, with no further payment due.", "Art. 5"),
 6: ("red", "Renewal at an open price", "StreamNova may change the standard price at any time.",
     "The price can change at any time, and changes are only published on the website.",
     "No cap, and the contract gives no right to leave if the price rises.", NA, "Arts. 3, 4 and 6"),
 7: ("orange", "Account sharing", "may lead to suspension of the account without refund",
     "Suspension is possible, without refund. “Household” is not defined, so a relative or flatmate living elsewhere could count as outside it. You may keep paying for a suspended account (Art. 5): to verify with StreamNova.",
     "Loss of access with no money back, possibly while payments continue.", NA, "Art. 7"),
 8: ("orange", "Failed payment fee", "A failed payment incurs an administration fee of 15.",
     "A fee of 15, currency not stated. It is higher than one monthly payment and may apply each time a payment fails.",
     "One failed payment turns a 14.99 bill into 14.99 + 15 = 29.99.",
     "The fee equals the provider's real cost, is charged once per missed monthly payment, and is not charged if payment succeeds within 7 days.", "Art. 8"),
 9: ("orange", "Unnamed governing law", "the laws of the country where StreamNova Media Ltd is registered",
     "The law is that of the provider's country, which the document never names, and there is no court or dispute clause. You cannot tell which consumer rights apply to you: to verify with an official source or a professional once the country is known.",
     "You cannot tell which country's protections apply to you.",
     "The contract names the country, the court and the full postal address of StreamNova Media Ltd.", "Art. 9"),
}
FR = {
 1: ("green", "Objet", NA, "Aucun point inquiétant relevé dans cette clause lors de cette lecture.", NA, NA, "Art. 1"),
 2: ("green", "Prix", NA, "Aucun point inquiétant relevé dans cette clause lors de cette lecture. À préciser tout de même : seul le prix de 1 890 euros est indiqué TTC, pas celui de 149 euros.",
     "Demandez si les 149 euros sont TTC et ce que comprend l'installation.", NA, "Art. 2"),
 3: ("red", "Acompte perdu", "l'acompte reste acquis au vendeur",
     "40 % payés d'avance ; ils restent au vendeur si vous annulez, sans exception écrite (retard, autre modèle, défaut). Le contrat ne dit pas que l'acompte vous est rendu si le vendeur ne livre pas. On ne sait pas si les 40 % portent sur 1 890 € ou sur 2 039 €.",
     "40 % de 1 890 = 756 € ; 40 % de 2 039 = 815,60 €. Le solde serait alors de 1 134 € ou de 1 223,40 €.",
     "Si le vendeur annule, ne peut livrer ou dépasse la date de livraison convenue, l'acompte est intégralement remboursé sous 14 jours.", "Art. 3"),
 4: ("red", "Retard sans recours", "ni à annulation ni à indemnité",
     "Le délai est seulement indicatif ; un retard ne permet ni d'annuler ni d'obtenir une indemnité. Aucune date limite : une livraison à 20 semaines resterait sans conséquence écrite pour le vendeur, et comme annuler coûte l'acompte (art. 3), vous restez lié. La loi de votre pays peut vous donner des droits malgré cette clause ; à vérifier auprès d'une source officielle ou d'un professionnel.",
     "12 semaines, c'est environ 3 mois ; au-delà, vos 756 € (ou 815,60 €) restent immobilisés.",
     "Le vendeur s'engage à livrer au plus tard le [date]. Au-delà de [15] jours de retard, l'acheteur peut annuler et obtenir le remboursement de l'acompte.", "Art. 4"),
 5: ("orange", "Modèle remplaçable", "livrer un modèle similaire",
     "Le vendeur peut livrer un autre modèle s'il n'a plus celui commandé ; « similaire » n'est pas défini. Refuser le remplaçant reviendrait probablement à annuler, donc à perdre l'acompte (art. 3).",
     "Vous pouvez attendre 8 à 12 semaines et recevoir autre chose que la réf. EX-404.",
     "Le modèle de remplacement est au moins équivalent (dimensions, tissu, prix) ; l'acheteur peut le refuser et obtenir le remboursement de l'acompte.", "Art. 5"),
 6: ("orange", "Garantie limitée", "Les tissus et la mousse ne sont pas garantis.",
     "2 ans sur la structure ; tissus et mousse exclus. L'assise et le revêtement, qui s'usent le plus, sont hors de cette garantie. Le point de départ des 2 ans n'est pas indiqué.",
     "En cas de défaut de tissu ou de mousse, ce contrat ne vous offre rien.",
     "Les tissus et la mousse sont garantis [X] ans à compter de la livraison.", "Art. 6"),
 7: ("red", "Réclamations bloquées", "aucune réclamation ne sera acceptée ensuite",
     "Les réserves doivent être écrites sur le bon de livraison ; ensuite, aucune réclamation. Un défaut non visible à la livraison (couture, mousse, structure) n'aurait aucun recours prévu, ce qui entre en tension avec la garantie de 2 ans de l'art. 6. La loi de votre pays peut vous protéger malgré cette clause ; à vérifier.",
     "Vous devez contrôler un canapé d'angle le jour de la livraison, au moment de payer le solde (1 134 € ou 1 223,40 €).",
     "L'acheteur peut signaler par écrit un défaut non visible à la livraison dans un délai de [X] jours à compter de la livraison ou de l'installation.", "Art. 7"),
 8: ("green", "Paiement du solde", NA, "Aucun point inquiétant relevé dans cette clause lors de cette lecture. Voir l'art. 7 pour le lien avec le solde.", NA, NA, "Art. 8"),
}
def build(contract, turn1, turn2, table, var, out, lead, q_in, q_out):
    cl = clauses(contract); c_norm = norm(open(contract, encoding="utf-8").read()); a_norm = norm(open(turn2, encoding="utf-8").read())
    arr = []
    for n in sorted(table):
        lvl, topic, quote, fact, cons, neg, ref = table[n]
        title, text = cl[n]
        if quote != NA:
            if norm(quote) not in c_norm: sys.exit(f"{out}: quote of clause {n} not in the contract: {quote}")
            if norm(quote) not in a_norm: sys.exit(f"{out}: quote of clause {n} not in the full analysis: {quote}")
        arr.append(dict(n=n, title=title, text=text, level=lvl, topic=topic, ref=ref, quote=(f"“{quote}”" if quote != NA else NA), fact=fact, cons=cons, neg=neg))
    quick = open(turn1, encoding="utf-8").read().strip("\n")
    data = dict(ask=q_in, ask_full=q_out, quick=quick, clauses=arr)
    open(out, "w", encoding="utf-8").write(f"window.{var}=" + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
    print(out, "clauses", len(arr), "quick words", len([w for w in quick.split() if re.search(r"[A-Za-zÀ-ÿ0-9]", w)]))
build("tests/contracts/01-subscription.md", "tests/results/round3/demo/01-turn1.md", "tests/results/round3/demo/01-turn2.md", EN, "BRAIN972_DEMO", "assets/demo-data.js", None,
      "I'm about to sign this. Can you help me understand it?", "full analysis")
build("tests/contracts/06-achat.md", "tests/results/round3/demo/06-turn1.md", "tests/results/round3/demo/06-turn2.md", FR, "BRAIN972_DEMO_FR", "assets/demo-data-fr.js", None,
      "Je m'apprête à signer ceci. Pouvez-vous m'aider à le comprendre ?", "analyse complète")
