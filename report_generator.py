import json

def generate_report(data):

    with open("analysis_report.html","w") as f:

        html=f"""
        <html>
        <body style='background:black;color:lime;font-family:consolas'>
        <h1>SOC Malware Analysis Report</h1>
        <pre>{json.dumps(data,indent=4)}</pre>
        </body>
        </html>
        """

        f.write(html)