# Set the URL and destination file path
URL="https://github.com/deep-privacy/SA-toolkit/releases/download/hifigan_bn_tdnnf_wav2vec2_vq_48_v1/final.pt"
DEST_FILE="$HOME/.cache/torch/hub/checkpoints/hifigan_bn_tdnnf_wav2vec2_vq_48_v1/final.pt"

# Ensure the destination directory exists
mkdir -p "$(dirname "$DEST_FILE")"

# Loop until wget succeeds (exits with code 0)
until wget -c "$URL" -O "$DEST_FILE"; do
    echo "Download interrupted. Retrying in 5 seconds..."
    sleep 5
done

echo "Download complete! 🎉"