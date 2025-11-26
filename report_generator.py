from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm

def generate_report(best, dcf_df, var95, cvar95, stress):
    c = canvas.Canvas("Quant_Report.pdf", pagesize=A4)
    w, h = A4

    c.setFont("Helvetica-Bold", 18)
    c.drawString(2*cm, h-2*cm, "European Quant Portfolio Report")

    c.setFont("Helvetica", 12)
    y = h-3.5*cm
    c.drawString(2*cm, y, "Best Portfolio (Monte Carlo):")
    y -= 0.6*cm
    c.drawString(2*cm, y, f"Return: {best['Return']:.4f}")
    y -= 0.6*cm
    c.drawString(2*cm, y, f"Volatility: {best['Volatility']:.4f}")
    y -= 0.6*cm
    c.drawString(2*cm, y, f"Sharpe: {best['Sharpe']:.4f}")

    y -= 1*cm
    c.drawString(2*cm, y, f"VaR 95%: {var95:.4f}")
    y -= 0.6*cm
    c.drawString(2*cm, y, f"CVaR 95%: {cvar95:.4f}")

    y -= 1*cm
    c.drawString(2*cm, y, "Stress Tests:")
    for k,v in stress.items():
        y -= 0.6*cm
        c.drawString(2*cm, y, f"{k}: {v:.4f}")

    c.showPage()
    c.drawImage("efficient_frontier.png", 2*cm, 10*cm, width=15*cm)
    c.drawImage("equity_curve.png", 2*cm, 4*cm, width=15*cm)
    c.showPage()
    c.drawImage("correlation_heatmap.png", 2*cm, 6*cm, width=15*cm)

    c.save()
    print("PDF generated: Quant_Report.pdf")

