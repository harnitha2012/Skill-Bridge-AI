import streamlit as st
from streamlit_webrtc import webrtc_streamer

st.title("SkillBridge AI - Media Test")

st.write("Testing microphone and camera")

webrtc_streamer(
    key="skillbridge_test",
    media_stream_constraints={
        "video": True,
        "audio": True
    },
    rtc_configuration={
        "iceServers": [
            {"urls": ["stun:stun.l.google.com:19302"]}
        ]
    }
)