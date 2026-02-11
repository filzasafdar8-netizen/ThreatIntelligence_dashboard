from flask import Flask, render_template
import pandas as pd
import plotly.express as px
import plotly
import json

app = Flask(__name__)

@app.route('/')
def dashboard():
    # Load CSVs
    ip_data = pd.read_csv("data/ip_blacklist.csv")
    malware_data = pd.read_csv("data/malware_hashes.csv")
    phishing_data = pd.read_csv("data/phishing_urls.csv")

    # Summary stats
    total_ips = len(ip_data)
    total_malware = len(malware_data)
    total_phishing = len(phishing_data)

    top_ip = ip_data.sort_values(by='Reports', ascending=False).iloc[0]
    top_malware = malware_data.sort_values(by='Reports', ascending=False).iloc[0]
    top_phishing = phishing_data.sort_values(by='Reports', ascending=False).iloc[0]

    # Charts
    ip_chart = px.bar(ip_data.groupby('Country')['Reports'].sum().reset_index(), x='Country', y='Reports', title='IP Reports by Country')
    malware_chart = px.pie(malware_data, names='Type', values='Reports', title='Malware Types Distribution')
    phishing_chart = px.bar(phishing_data, x='Domain', y='Reports', title='Phishing Reports by Domain')

    ip_graphJSON = json.dumps(ip_chart, cls=plotly.utils.PlotlyJSONEncoder)
    malware_graphJSON = json.dumps(malware_chart, cls=plotly.utils.PlotlyJSONEncoder)
    phishing_graphJSON = json.dumps(phishing_chart, cls=plotly.utils.PlotlyJSONEncoder)

    return render_template(
        "index.html",
        total_ips=total_ips,
        total_malware=total_malware,
        total_phishing=total_phishing,
        top_ip=top_ip,
        top_malware=top_malware,
        top_phishing=top_phishing,
        ip_graphJSON=ip_graphJSON,
        malware_graphJSON=malware_graphJSON,
        phishing_graphJSON=phishing_graphJSON
    )

if __name__ == "__main__":
    app.run(debug=True)