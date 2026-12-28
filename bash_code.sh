# Use the following code to access the NewsGPT app from GitBash.
#  Replace the URL parameter with your desired news article's url.

curl -G "http://localhost:8000/summary" \
  --data-urlencode "URL=https://www.theguardian.com/world/2023/sep/10/chinas-good-for-marriage-womens-trend-ignites-social-media-debate"
