from flask import Flask, request, render_template
import requests

app = Flask(__name__)

def get_drug_interactions(drug_name):
    url = f"https://api.fda.gov/drug/label.json?search=drug_interactions:{drug_name}&limit=1"

    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            if data.get('results'):
                interactions = data['results'][0].get('drug_interactions', [])
                return interactions
        return None
    except:
        return None


@app.route('/', methods=['GET', 'POST'])
def home():
    results = None
    error = None

    if request.method == 'POST':
        drug1 = request.form.get('drug1').strip()
        drug2 = request.form.get('drug2').strip()

        # Check both directions
        interactions1 = get_drug_interactions(drug1)
        interactions2 = get_drug_interactions(drug2)

        found_interaction = False

        # Check if drug2 is mentioned in drug1's interactions
        if interactions1:
            if isinstance(interactions1, list):
                interaction_text1 = ' '.join(interactions1).lower()
            else:
                interaction_text1 = interactions1.lower()

            if drug2.lower() in interaction_text1:
                found_interaction = True

        # Check if drug1 is mentioned in drug2's interactions
        if interactions2 and not found_interaction:
            if isinstance(interactions2, list):
                interaction_text2 = ' '.join(interactions2).lower()
            else:
                interaction_text2 = interactions2.lower()

            if drug1.lower() in interaction_text2:
                found_interaction = True

        if found_interaction:
            results = {
                'status': 'danger',
                'title': '⚠️ Potential Interaction Found!',
                'messages': [f'{drug1} and {drug2} may interact.', 'Please consult a healthcare professional.']
            }
        elif interactions1 or interactions2:
            results = {
                'status': 'success',
                'title': '✓ No Direct Interaction Found',
                'messages': [f'No interaction between {drug1} and {drug2} was found in our database.',
                             'This does not guarantee safety. Always consult a pharmacist.']
            }
        else:
            error = f"Could not find information for {drug1} or {drug2}"

    return render_template('index.html', results=results, error=error)

if __name__ == '__main__':
    app.run(debug=True)