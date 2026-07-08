# app.py
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/like', methods=['GET', 'OPTIONS'])
def like_api():
    # Handle CORS
    if request.method == 'OPTIONS':
        response = jsonify({})
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Methods', 'GET, OPTIONS')
        return response
    
    # Get UID from query parameter
    uid = request.args.get('uid')
    
    if not uid:
        return jsonify({
            "Level": "NA",
            "LikesGivenByAPI": 0,
            "LikesafterCommand": 0,
            "LikesbeforeCommand": 0,
            "PlayerNickname": "NA",
            "Region": "NA",
            "ReleaseVersion": "NA",
            "UID": "NA",
            "status": 0,
            "error": "UID parameter is required"
        })
    
    try:
        # Call old API
        old_api_url = f"https://semy20likes.vercel.app/like?uid={uid}"
        response = requests.get(old_api_url)
        data = response.json()
        
        # Get before and after likes
        likes_before = data.get('LikesBefore', 0)
        likes_after = data.get('LikesAfter', 0)
        
        # Calculate likes given (difference between after and before)
        likes_given = likes_after - likes_before
        
        # Return in your exact format
        return jsonify({
            "Level": "NA",
            "LikesGivenByAPI": likes_given,
            "LikesafterCommand": likes_after,
            "LikesbeforeCommand": likes_before,
            "PlayerNickname": data.get('PlayerNickname', 'NA'),
            "Region": "NA",
            "ReleaseVersion": "NA",
            "UID": int(uid) if uid.isdigit() else 0,
            "status": 1
        })
        
    except Exception as e:
        return jsonify({
            "Level": "NA",
            "LikesGivenByAPI": 0,
            "LikesafterCommand": 0,
            "LikesbeforeCommand": 0,
            "PlayerNickname": "NA",
            "Region": "NA",
            "ReleaseVersion": "NA",
            "UID": uid if uid else "NA",
            "status": 0,
            "error": str(e)
        })

# Root route for testing
@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "message": "API is working! Use /like?uid=YOUR_UID",
        "example": "https://your-api.vercel.app/like?uid=1888968240"
    })

if __name__ == '__main__':
    app.run(debug=True)
