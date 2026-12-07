
#const AMAZON_GIFT_CODE = "FQA7-7GYDPR-39C5";


import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="誕生日おめでと",
    page_icon="🖥️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Streamlitの余白・ヘッダー等を隠し、ゲーム画面をフルスクリーン表示するCSS
st.markdown(
    """
    <style>
        header[data-testid="stHeader"],
        footer,
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        [data-testid="stStatusWidget"] {
            display: none !important;
        }
        .stApp, .main, .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
            overflow: hidden !important;
            background-color: #000000 !important;
        }
        iframe {
            position: fixed !important;
            top: 0 !important;
            left: 0 !important;
            width: 100vw !important;
            height: 100dvh !important;
            border: none !important;
            z-index: 9999 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

GAME_HTML = r"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>姉妹認証システム 98 - SISTER AUTHENTICATION SYSTEM 98</title>
<style>
  :root {
    --win-teal: #008080;
    --win-gray: #c0c0c0;
    --win-light: #dfdfdf;
    --win-white: #ffffff;
    --win-dark: #808080;
    --win-darker: #404040;
    --win-blue: #000080;
    --win-blue-grad: #1084d0;
    --bsod-blue: #0000aa;
    --font-ui: "MS PGothic", "ＭＳ Ｐゴシック", "Hiragino Kaku Gothic ProN", "Yu Gothic", sans-serif;
    --font-mono: "MS Gothic", "ＭＳ ゴシック", "Osaka-Mono", "Consolas", "Courier New", monospace;
  }

  * {
    box-sizing: border-box;
    -webkit-tap-highlight-color: transparent;
  }

  html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    height: 100dvh;
    overflow: hidden;
    font-family: var(--font-ui);
    font-size: 14px;
    color: #000000;
    background: #000000;
    user-select: none;
  }

  /* Global Floating Sound Toggle (Pre-desktop stages) */
  #pre-audio-ctrl {
    position: fixed;
    top: 10px;
    right: 12px;
    z-index: 9000;
    display: none;
    align-items: center;
    gap: 6px;
    background: rgba(30, 30, 30, 0.85);
    color: #ffffff;
    border: 1px solid #666666;
    padding: 4px 10px;
    font-family: var(--font-mono);
    font-size: 12px;
    cursor: pointer;
  }

  /* 3D Bevel Utilities */
  .win-outset {
    background: var(--win-gray);
    border-top: 2px solid var(--win-white);
    border-left: 2px solid var(--win-white);
    border-right: 2px solid var(--win-darker);
    border-bottom: 2px solid var(--win-darker);
    box-shadow: inset 1px 1px 0 var(--win-light), inset -1px -1px 0 var(--win-dark);
  }

  .win-inset {
    background: var(--win-white);
    border-top: 2px solid var(--win-dark);
    border-left: 2px solid var(--win-dark);
    border-right: 2px solid var(--win-white);
    border-bottom: 2px solid var(--win-white);
    box-shadow: inset 1px 1px 0 var(--win-darker), inset -1px -1px 0 var(--win-light);
  }

  .win-btn {
    background: var(--win-gray);
    color: #000000;
    font-family: var(--font-ui);
    font-size: 13px;
    padding: 5px 14px;
    cursor: pointer;
    border-top: 2px solid var(--win-white);
    border-left: 2px solid var(--win-white);
    border-right: 2px solid var(--win-darker);
    border-bottom: 2px solid var(--win-darker);
    box-shadow: inset 1px 1px 0 var(--win-light), inset -1px -1px 0 var(--win-dark);
    outline: none;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 4px;
    min-height: 30px;
    text-decoration: none;
  }

  .win-btn:active:not(:disabled) {
    border-top: 2px solid var(--win-darker);
    border-left: 2px solid var(--win-darker);
    border-right: 2px solid var(--win-white);
    border-bottom: 2px solid var(--win-white);
    box-shadow: inset 1px 1px 0 var(--win-dark);
    padding: 6px 13px 4px 15px;
  }

  .win-btn:disabled {
    color: var(--win-dark);
    text-shadow: 1px 1px 0 var(--win-white);
    cursor: not-allowed;
  }

  .win-btn.primary {
    font-weight: bold;
    outline: 1px dotted #000;
    outline-offset: -4px;
  }

  /* ==========================================
     NOTICE SCREEN (注意書き)
     ========================================== */
  #notice-screen {
    position: fixed;
    inset: 0;
    background: #000000;
    color: #ffffff;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 24px;
    z-index: 8000;
    text-align: center;
    opacity: 1;
    transition: opacity 1.1s ease-in-out;
  }

  #notice-screen.fade-out {
    opacity: 0;
  }

  .notice-lines {
    max-width: 92vw;
    width: 100%;
  }

  .notice-line {
    font-family: var(--font-ui);
    font-size: clamp(15px, 4vw, 22px);
    line-height: 2.1;
    letter-spacing: 0.04em;
    color: #ffffff;
    opacity: 0;
    transition: opacity 1.0s ease-in-out;
    word-break: keep-all;
    overflow-wrap: break-word;
  }

  .notice-line.visible {
    opacity: 1;
  }

  /* ==========================================
     STAGE 0: PC POWER ON & BIOS
     ========================================== */
  #power-screen {
    position: fixed;
    inset: 0;
    background: #000000;
    display: none;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    z-index: 7000;
    padding: 20px;
  }

  .power-chassis {
    background: #242424;
    border: 3px solid #444444;
    box-shadow: inset 2px 2px 0 #555, inset -2px -2px 0 #111, 0 0 30px rgba(0,0,0,0.9);
    padding: 32px 40px;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 18px;
  }

  .power-led {
    width: 12px;
    height: 12px;
    border-radius: 50%;
    background: #331100;
    border: 1px solid #000;
  }

  .power-led.on {
    background: #00ff44;
    box-shadow: 0 0 10px #00ff44;
  }

  .power-btn {
    width: 112px;
    height: 112px;
    border-radius: 50%;
    background: radial-gradient(circle at 35% 35%, #e8e8e8, #999999 70%, #666666);
    border: 4px solid #333;
    box-shadow: 0 6px 0 #111, inset 0 2px 4px #fff;
    color: #111;
    font-family: var(--font-mono);
    font-weight: bold;
    font-size: 18px;
    letter-spacing: 1px;
    cursor: pointer;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 4px;
    transition: transform 0.08s;
  }

  .power-btn:active {
    transform: translateY(4px);
    box-shadow: 0 2px 0 #111;
  }

  #bios-screen {
    position: fixed;
    inset: 0;
    background: #000000;
    color: #e6e6e6;
    font-family: var(--font-mono);
    font-size: clamp(12px, 3.2vw, 15px);
    line-height: 1.55;
    padding: 20px;
    display: none;
    z-index: 6900;
    overflow-y: auto;
    white-space: pre-wrap;
    word-break: break-word;
  }

  /* ==========================================
     RETRO LOADING SCREEN
     ========================================== */
  #loading-screen {
    position: fixed;
    inset: 0;
    background: #04081a;
    color: #ffffff;
    font-family: var(--font-mono);
    display: none;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 24px;
    z-index: 6800;
  }

  .win98-logo-box {
    display: flex;
    flex-direction: column;
    align-items: center;
    margin-bottom: 24px;
  }

  .win98-logo-title {
    font-size: clamp(20px, 5vw, 28px);
    font-weight: bold;
    letter-spacing: 1px;
    margin-top: 12px;
    font-family: var(--font-ui);
  }

  .win98-logo-sub {
    font-size: 12px;
    color: #99bbff;
    margin-top: 2px;
  }

  .loading-msg-area {
    min-height: 24px;
    font-size: 13px;
    color: #d8e6ff;
    margin-bottom: 14px;
    text-align: center;
  }

  .retro-bar-frame {
    width: 100%;
    max-width: 340px;
    height: 22px;
    border: 2px solid #808080;
    border-top-color: #404040;
    border-left-color: #404040;
    border-right-color: #ffffff;
    border-bottom-color: #ffffff;
    background: #000000;
    padding: 2px;
  }

  .retro-bar-fill {
    height: 100%;
    width: 0%;
    background: repeating-linear-gradient(
      90deg,
      #1084d0 0px,
      #1084d0 10px,
      #000000 10px,
      #000000 13px
    );
  }

  .loading-flicker {
    animation: retroFlicker 0.14s steps(2, end) 2;
  }

  @keyframes retroFlicker {
    0% { opacity: 1; }
    50% { opacity: 0.55; }
    100% { opacity: 1; }
  }

  /* ==========================================
     STAGE 1: LOGIN SYSTEM (Square-ish Rectangle)
     ========================================== */
  #login-screen {
    position: fixed;
    inset: 0;
    background: var(--win-teal);
    display: none;
    align-items: center;
    justify-content: center;
    padding: 16px;
    z-index: 6500;
  }

  .login-dialog {
    width: 340px;
    max-width: 92vw;
    min-height: 310px;
    display: flex;
    flex-direction: column;
  }

  .login-body {
    padding: 16px 18px 18px;
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }

  .login-top-row {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 12px;
  }

  /* ==========================================
     DESKTOP & WINDOWS
     ========================================== */
  #desktop {
    position: fixed;
    inset: 0;
    background: var(--win-teal);
    display: none;
    flex-direction: column;
  }

  #desktop-area {
    position: relative;
    flex: 1;
    width: 100%;
    overflow: hidden;
  }

  #desktop-icons {
    position: absolute;
    top: 12px;
    left: 12px;
    display: flex;
    flex-direction: column;
    flex-wrap: wrap;
    align-content: flex-start;
    max-height: calc(100% - 20px);
    gap: 10px;
    z-index: 5;
  }

  .desk-icon {
    width: 82px;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    cursor: pointer;
    padding: 4px;
    border: 1px solid transparent;
  }

  .desk-icon:hover {
    background: rgba(0, 0, 128, 0.25);
    border: 1px dotted #ffffff;
  }

  .desk-icon-label {
    margin-top: 4px;
    color: #ffffff;
    font-size: 12px;
    line-height: 1.25;
    text-shadow: 1px 1px 0 #000000;
    word-break: break-word;
  }

  .new-badge {
    background: #ff0000;
    color: #ffff00;
    font-size: 10px;
    font-weight: bold;
    padding: 0 4px;
    margin-bottom: 2px;
    border: 1px solid #ffffff;
    animation: blinkBadge 1s infinite;
  }

  .start-badge {
    background: #000080;
    color: #ffff00;
    font-size: 10px;
    font-weight: bold;
    padding: 0 4px;
    margin-bottom: 2px;
    border: 1px solid #ffffff;
    animation: blinkBadge 1.2s infinite;
  }

  @keyframes blinkBadge {
    0%, 49% { opacity: 1; }
    50%, 100% { opacity: 0.45; }
  }

  .win-window {
    position: absolute;
    display: flex;
    flex-direction: column;
    max-width: calc(100vw - 12px);
    max-height: calc(100dvh - 50px);
    box-shadow: 2px 2px 0 rgba(0,0,0,0.45);
  }

  .win-window.hidden {
    display: none !important;
  }

  .win-titlebar {
    background: linear-gradient(90deg, var(--win-blue), var(--win-blue-grad));
    color: #ffffff;
    padding: 3px 4px 3px 6px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-weight: bold;
    font-size: 13px;
    cursor: move;
    touch-action: none;
    min-height: 24px;
    gap: 6px;
  }

  .win-titlebar.inactive {
    background: #808080;
    color: #dfdfdf;
  }

  .win-title-left {
    display: flex;
    align-items: center;
    gap: 5px;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }

  .win-title-controls {
    display: flex;
    gap: 2px;
    flex-shrink: 0;
  }

  .win-ctrl-btn {
    width: 18px;
    height: 16px;
    background: var(--win-gray);
    color: #000000;
    font-family: var(--font-mono);
    font-size: 11px;
    font-weight: bold;
    line-height: 12px;
    text-align: center;
    border-top: 1px solid var(--win-white);
    border-left: 1px solid var(--win-white);
    border-right: 1px solid var(--win-darker);
    border-bottom: 1px solid var(--win-darker);
    cursor: pointer;
    padding: 0;
  }

  .win-body {
    padding: 12px;
    overflow-y: auto;
    overflow-x: hidden;
    flex: 1;
    font-size: 14px;
    line-height: 1.5;
  }

  /* Taskbar */
  #taskbar {
    height: 36px;
    background: var(--win-gray);
    border-top: 2px solid var(--win-white);
    display: flex;
    align-items: center;
    padding: 2px 4px;
    gap: 4px;
    z-index: 3000;
    flex-shrink: 0;
  }

  #start-btn {
    font-weight: bold;
    padding: 2px 8px;
    height: 28px;
    font-size: 13px;
    flex-shrink: 0;
  }

  #taskbar-tasks {
    flex: 1;
    display: flex;
    align-items: center;
    gap: 4px;
    overflow-x: auto;
    height: 28px;
  }

  .task-item {
    height: 26px;
    min-width: 72px;
    max-width: 160px;
    padding: 2px 8px;
    font-size: 12px;
    background: var(--win-gray);
    border-top: 2px solid var(--win-white);
    border-left: 2px solid var(--win-white);
    border-right: 2px solid var(--win-darker);
    border-bottom: 2px solid var(--win-darker);
    cursor: pointer;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    display: flex;
    align-items: center;
    flex-shrink: 0;
  }

  .task-item.active {
    background: #dfdfdf;
    font-weight: bold;
    border-top: 2px solid var(--win-darker);
    border-left: 2px solid var(--win-darker);
    border-right: 2px solid var(--win-white);
    border-bottom: 2px solid var(--win-white);
  }

  #tray {
    height: 28px;
    padding: 0 6px;
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 12px;
    flex-shrink: 0;
    background: var(--win-gray);
    border-top: 2px solid var(--win-dark);
    border-left: 2px solid var(--win-dark);
    border-right: 2px solid var(--win-white);
    border-bottom: 2px solid var(--win-white);
  }

  #vol-slider {
    width: 55px;
    accent-color: #000080;
    cursor: pointer;
  }

  @media (max-width: 520px) {
    #vol-slider { width: 38px; }
    .desk-icon { width: 68px; }
    #desktop-icons {
      top: 8px;
      left: 8px;
      gap: 6px;
    }
  }

  /* Start Menu */
  #start-menu {
    position: fixed;
    left: 4px;
    bottom: 38px;
    width: 240px;
    z-index: 3500;
    display: none;
    flex-direction: row;
  }

  #start-menu.open { display: flex; }

  .start-sidebar {
    width: 26px;
    background: linear-gradient(180deg, #000080, #1084d0);
    color: #ffffff;
    writing-mode: vertical-rl;
    transform: rotate(180deg);
    padding: 8px 3px;
    font-weight: bold;
    font-size: 14px;
    letter-spacing: 1px;
  }

  .start-items {
    flex: 1;
    padding: 3px;
    display: flex;
    flex-direction: column;
  }

  .start-item {
    padding: 7px 10px;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 13px;
  }

  .start-item:hover {
    background: var(--win-blue);
    color: #ffffff;
  }

  .start-sep {
    height: 1px;
    background: var(--win-dark);
    border-bottom: 1px solid var(--win-white);
    margin: 4px 2px;
  }

  /* Stage Common UI */
  .stage-banner {
    background: #000080;
    color: #ffffff;
    padding: 6px 10px;
    font-weight: bold;
    font-family: var(--font-mono);
    margin-bottom: 10px;
    font-size: 13px;
  }

  .sys-msg {
    background: #ffffe1;
    border: 1px solid #808080;
    padding: 8px 10px;
    margin-bottom: 10px;
    font-size: 13px;
  }

  .form-row {
    margin-bottom: 10px;
  }

  .form-row label {
    display: block;
    font-weight: bold;
    margin-bottom: 3px;
    font-size: 13px;
  }

  .win-input {
    width: 100%;
    padding: 5px 7px;
    font-family: var(--font-ui);
    font-size: 14px;
    color: #000000;
    background: #ffffff;
    border-top: 2px solid var(--win-dark);
    border-left: 2px solid var(--win-dark);
    border-right: 2px solid var(--win-white);
    border-bottom: 2px solid var(--win-white);
    outline: none;
  }

  .reply-box {
    background: #f4f4f4;
    border-left: 3px solid #000080;
    padding: 7px 10px;
    margin-top: 8px;
    font-size: 13px;
  }

  .error-box {
    background: #ffe8e8;
    border-left: 3px solid #cc0000;
    color: #990000;
    padding: 7px 10px;
    margin-top: 8px;
    font-size: 13px;
    font-weight: bold;
  }

  .dajare-box {
    background: #fff0f5;
    border: 2px dashed #cc0066;
    padding: 10px;
    margin: 10px 0;
    text-align: center;
    font-weight: bold;
    color: #990044;
  }

  /* Runaway Container */
  .runaway-area {
    position: relative;
    min-height: 115px;
    padding: 10px;
    border: 1px dashed #808080;
    background: #d4d0c8;
    margin-top: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 16px;
    flex-wrap: wrap;
    overflow: hidden;
  }

  .runaway-btn-abs {
    position: absolute !important;
    z-index: 10;
    transition: left 0.1s ease-out, top 0.1s ease-out;
  }

  /* BSOD Overlay */
  #bsod-overlay {
    position: fixed;
    inset: 0;
    background: var(--bsod-blue);
    color: #ffffff;
    font-family: var(--font-mono);
    z-index: 4000;
    display: none;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 20px;
    overflow-y: auto;
  }

  #bsod-overlay.active { display: flex; }

  .bsod-box {
    max-width: 560px;
    width: 100%;
    text-align: center;
  }

  .bsod-badge {
    display: inline-block;
    background: #aaaaaa;
    color: var(--bsod-blue);
    font-weight: bold;
    padding: 2px 12px;
    margin-bottom: 14px;
    font-size: 15px;
  }

  .bsod-title {
    font-size: 32px;
    font-weight: bold;
    letter-spacing: 2px;
    margin-bottom: 8px;
  }

  .bsod-btn {
    background: #cccccc;
    color: #000088;
    border: 2px solid #ffffff;
    padding: 7px 16px;
    font-family: var(--font-mono);
    font-weight: bold;
    cursor: pointer;
    font-size: 14px;
  }
  .bsod-btn:hover { background: #ffffff; }

  /* ==========================================
     STAGE 6: TASK CENTER 98 STYLES
     ========================================== */
  .task-progress-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 12px;
    font-weight: bold;
    margin-bottom: 4px;
  }

  .task-progress-track {
    height: 14px;
    background: #ffffff;
    border: 1px solid #404040;
    margin-bottom: 10px;
    padding: 1px;
  }

  .task-progress-fill {
    height: 100%;
    background: #000080;
    transition: width 0.25s;
  }

  .task-op-area {
    background: #dcdcdc;
    border: 2px inset #ffffff;
    padding: 12px;
    min-height: 210px;
    position: relative;
  }

  /* Task 1: File Org */
  .t1-grid {
    display: flex;
    flex-direction: column;
    gap: 14px;
  }
  .t1-row {
    display: flex;
    justify-content: space-around;
    flex-wrap: wrap;
    gap: 8px;
  }
  .t1-chip {
    background: #ffffff;
    border: 2px outset #ffffff;
    padding: 8px 10px;
    cursor: pointer;
    text-align: center;
    min-width: 92px;
    font-size: 12px;
    font-weight: bold;
    touch-action: manipulation;
  }
  .t1-chip.selected {
    background: #000080;
    color: #ffffff;
    border: 2px solid #ffff00;
  }
  .t1-folder {
    background: #fff3b0;
    border: 2px outset #ffffff;
    padding: 10px 12px;
    cursor: pointer;
    text-align: center;
    min-width: 100px;
    font-size: 12px;
    font-weight: bold;
  }
  .t1-folder.drag-over {
    background: #ffe066;
    outline: 2px dashed #000080;
  }

  /* Task 2: Clean Up */
  .t2-files {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 10px;
    margin-bottom: 12px;
  }
  .t2-file {
    background: #ffffff;
    border: 1px solid #666;
    padding: 10px 6px;
    text-align: center;
    cursor: pointer;
    font-size: 12px;
    font-weight: bold;
    word-break: break-all;
  }
  .t2-file:hover { background: #e8eef8; }
  .t2-file.deleted {
    opacity: 0.25;
    pointer-events: none;
    text-decoration: line-through;
  }

  /* Task 3: Number Order */
  .t3-arena {
    position: relative;
    height: 200px;
    background: #ffffff;
    border: 1px solid #666;
    overflow: hidden;
  }
  .t3-num-btn {
    position: absolute;
    width: 46px;
    height: 46px;
    font-size: 18px;
    font-weight: bold;
    font-family: var(--font-mono);
    border-radius: 4px;
  }
  .t3-num-btn.done {
    background: #a3f7b5;
    color: #005500;
    border-color: #008000;
  }

  /* Task 5: Find Difference */
  .t5-boards {
    display: flex;
    justify-content: center;
    gap: 10px;
    flex-wrap: wrap;
  }
  .t5-svg-wrap {
    background: #ffffff;
    border: 2px solid #404040;
    padding: 4px;
    width: 47%;
    min-width: 145px;
    max-width: 195px;
    text-align: center;
  }
  .t5-svg-wrap svg {
    width: 100%;
    height: auto;
    display: block;
    cursor: pointer;
  }

  /* Task 6: Memory */
  .t6-show-grid {
    display: flex;
    justify-content: center;
    gap: 12px;
    flex-wrap: wrap;
    margin: 14px 0;
  }
  .t6-card {
    width: 68px;
    height: 68px;
    background: #ffffff;
    border: 2px solid #000080;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-size: 26px;
  }
  .t6-card span {
    font-size: 11px;
    font-weight: bold;
    margin-top: 2px;
  }
  .t6-choices {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 6px;
    margin: 10px 0;
  }
  .t6-choice-btn {
    background: #ffffff;
    border: 2px outset #fff;
    padding: 6px 2px;
    cursor: pointer;
    display: flex;
    flex-direction: column;
    align-items: center;
    font-size: 20px;
  }
  .t6-choice-btn span {
    font-size: 11px;
    margin-top: 2px;
  }
  .t6-choice-btn.picked {
    background: #cce0ff;
    border: 2px solid #000080;
    font-weight: bold;
  }

  /* Task 7: Final Task */
  .t7-arena {
    position: relative;
    height: 210px;
    background: #f0f0f0;
    border: 1px solid #666;
    overflow: hidden;
  }
  .t7-btn {
    position: absolute;
    min-width: 74px;
    min-height: 36px;
    font-weight: bold;
    transition: left 0.1s, top 0.1s;
  }

  /* Command Prompt */
  .cmd-screen {
    background: #000000;
    color: #ffffff;
    font-family: var(--font-mono);
    padding: 12px;
    font-size: 13px;
    line-height: 1.6;
    min-height: 240px;
  }

  .cmd-input {
    background: #000000;
    color: #00ff00;
    border: 1px solid #666666;
    font-family: var(--font-mono);
    font-size: 14px;
    padding: 4px 8px;
    width: 100%;
    max-width: 220px;
    outline: none;
  }

  /* Notepad */
  .notepad-menu {
    background: var(--win-gray);
    border-bottom: 1px solid var(--win-dark);
    padding: 2px 8px;
    font-size: 12px;
    display: flex;
    gap: 12px;
  }

  .notepad-sheet {
    background: #ffffff;
    padding: 12px;
    min-height: 200px;
    max-height: 52dvh;
    overflow-y: auto;
  }

  .notepad-text {
    font-family: var(--font-mono);
    font-size: 14px;
    line-height: 1.7;
    white-space: pre-wrap;
    word-break: break-word;
  }

  /* Amazon Gift Card Box in Notepad */
  .gift-card-box {
    margin-top: 14px;
    padding: 12px;
    background: #fff9e6;
    border: 2px solid #ff9900;
    font-family: var(--font-ui);
  }

  .gift-code-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    flex-wrap: wrap;
    background: #ffffff;
    border: 1px dashed #333333;
    padding: 8px 10px;
    margin: 8px 0 12px;
  }

  .gift-code-text {
    font-family: var(--font-mono);
    font-size: 16px;
    font-weight: bold;
    letter-spacing: 1px;
    color: #000080;
    user-select: text;
    word-break: break-all;
  }

  .gift-link-url {
    display: inline-block;
    color: #0000ee;
    text-decoration: underline;
    word-break: break-all;
    font-family: var(--font-mono);
    font-size: 13px;
    margin-bottom: 10px;
  }

  /* Recycle Bin List */
  .file-list {
    background: #ffffff;
    padding: 8px;
    min-height: 150px;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(110px, 1fr));
    gap: 10px;
    align-content: start;
  }

  .file-item {
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    padding: 6px;
    cursor: pointer;
    border: 1px solid transparent;
    font-size: 12px;
  }

  .file-item:hover {
    background: #e8eef8;
    border: 1px dotted #000080;
  }

  /* Modal Dialogs */
  #modal-backdrop {
    position: fixed;
    inset: 0;
    background: rgba(0, 0, 0, 0.35);
    z-index: 8500;
    display: none;
    align-items: center;
    justify-content: center;
    padding: 14px;
  }

  #modal-backdrop.open { display: flex; }

  .modal-win {
    width: 100%;
    max-width: 390px;
  }

  .modal-content {
    display: flex;
    gap: 12px;
    align-items: flex-start;
    margin-bottom: 14px;
  }

  .modal-actions {
    display: flex;
    justify-content: center;
    gap: 10px;
    flex-wrap: wrap;
  }

  /* Tuna Toast */
  #tuna-toast {
    position: fixed;
    right: 12px;
    bottom: 46px;
    z-index: 4200;
    background: #ffffe1;
    border: 2px solid #000000;
    box-shadow: 2px 2px 0 rgba(0,0,0,0.4);
    padding: 7px 12px;
    font-size: 12px;
    font-weight: bold;
    display: none;
    cursor: pointer;
    max-width: 240px;
  }

  /* Final Shutdown Screen */
  #end-screen {
    position: fixed;
    inset: 0;
    background: #000000;
    color: #ff9900;
    font-family: var(--font-mono);
    z-index: 9500;
    display: none;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 24px;
  }
</style>
</head>
<body>

<!-- PRE-DESKTOP AUDIO MUTE BUTTON -->
<button id="pre-audio-ctrl" onclick="toggleMute()">🔊 音声ON</button>

<!-- 3. 最初の画面：注意書き -->
<div id="notice-screen">
  <div class="notice-lines">
    <div class="notice-line" id="nl-1">これは妹が勝手に作ったゲームです</div>
    <div class="notice-line" id="nl-2">実在の団体とは関係のないフィクションです</div>
    <div class="notice-line" id="nl-3">まあ、遊んでくれたら妹が喜びます。(約10分)</div>
  </div>
</div>

<!-- 4. STAGE 0: PC POWER ON -->
<div id="power-screen">
  <div class="power-chassis">
    <div style="font-family:var(--font-mono); color:#bbb; font-size:12px; letter-spacing:2px;">SISTER-PC 9800</div>
    <div class="power-led" id="power-led"></div>
    <button class="power-btn" id="power-btn">
      <span style="font-size:22px;">⏻</span>
      <span>POWER</span>
    </button>
    <div style="font-family:var(--font-mono); color:#888; font-size:11px;">電源ボタンを押して起動してください</div>
  </div>
</div>

<!-- BIOS SCREEN -->
<div id="bios-screen"></div>

<!-- 5. レトロなローディング画面 -->
<div id="loading-screen">
  <div class="win98-logo-box">
    <svg width="72" height="64" viewBox="0 0 72 64">
      <rect x="6" y="6" width="26" height="22" fill="#ff3b30" transform="skewY(-6)"/>
      <rect x="38" y="3" width="26" height="22" fill="#34c759" transform="skewY(6)"/>
      <rect x="6" y="34" width="26" height="22" fill="#007aff" transform="skewY(-6)"/>
      <rect x="38" y="31" width="26" height="22" fill="#ffcc00" transform="skewY(6)"/>
    </svg>
    <div class="win98-logo-title">Sister Windows <span style="color:#ffd43b;">98</span></div>
    <div class="win98-logo-sub">SISTER AUTHENTICATION SYSTEM</div>
  </div>
  <div class="loading-msg-area" id="loading-msg">Loading...</div>
  <div class="retro-bar-frame">
    <div class="retro-bar-fill" id="loading-bar"></div>
  </div>
  <div style="margin-top:10px; font-size:12px; color:#a0b0d0;" id="loading-bottom">Loading...</div>
</div>

<!-- 6. STAGE 1: LOGIN SYSTEM (正方形に近い長方形) -->
<div id="login-screen">
  <div class="win-outset login-dialog">
    <div class="win-titlebar" style="cursor:default;">
      <div class="win-title-left"><span>🔑</span><span>USER AUTHENTICATION</span></div>
    </div>
    <div class="login-body">
      <div>
        <div class="login-top-row">
          <div style="font-size:32px;">💻</div>
          <div>
            <div style="font-weight:bold; font-size:14px; color:#000080;">Sister Windows 98</div>
            <div style="font-size:13px;">ログインしてください。</div>
          </div>
        </div>
        <div class="form-row">
          <label for="login-id">ID：</label>
          <input class="win-input" id="login-id" autocomplete="off" placeholder="IDを入力">
        </div>
        <div class="form-row">
          <label for="login-pw">PASSWORD：</label>
          <input class="win-input" id="login-pw" type="password" autocomplete="off" placeholder="パスワードを入力">
        </div>
        <div id="login-msg" style="min-height:20px; font-size:12px; margin-top:4px;"></div>
        <div id="login-hint-box" style="display:none; margin-top:6px;"></div>
      </div>
      <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-top:10px;">
        <button class="win-btn" id="login-hint-btn" style="display:none; font-size:12px;">💡 ヒント</button>
        <div style="margin-left:auto;">
          <button class="win-btn primary" id="login-submit-btn">ログイン</button>
        </div>
      </div>
    </div>
  </div>
</div>

<!-- 7. DESKTOP -->
<div id="desktop">
  <div id="desktop-area">
    <div id="desktop-icons">
      <div class="desk-icon" onclick="openMyComputer()">
        <div id="icon-mycomp-svg"></div>
        <div class="desk-icon-label">マイコンピュータ</div>
      </div>
      <div class="desk-icon" onclick="openMyDocuments()">
        <div id="icon-mydoc-svg"></div>
        <div class="desk-icon-label">マイドキュメント</div>
      </div>
      <div class="desk-icon" onclick="openRecycleBin()">
        <div id="icon-bin-svg"></div>
        <div class="desk-icon-label">ごみ箱</div>
      </div>
      <div class="desk-icon" onclick="openMainApp()">
        <div class="start-badge" id="sister-start-badge">START</div>
        <div id="icon-main-svg"></div>
        <div class="desk-icon-label">SISTER SYSTEM 98</div>
      </div>
      <div class="desk-icon" onclick="openSystemInfo()">
        <div id="icon-sys-svg"></div>
        <div class="desk-icon-label">システム情報</div>
      </div>
      <div class="desk-icon" id="important-icon" style="display:none;" onclick="openImportantTxt()">
        <div class="new-badge">NEW!</div>
        <div id="icon-txt-svg"></div>
        <div class="desk-icon-label">重要.txt</div>
      </div>
      <div class="desk-icon" id="gift-icon" style="display:none;" onclick="openGiftTxt()">
        <div class="new-badge">NEW!</div>
        <div id="icon-gift-svg"></div>
        <div class="desk-icon-label">プレゼント.txt</div>
      </div>
    </div>

    <!-- Main System Window -->
    <div class="win-window win-outset hidden" id="win-main" style="width:510px; z-index:20;">
      <div class="win-titlebar" data-win="win-main">
        <div class="win-title-left">
          <span>🖥️</span>
          <span id="win-main-title">SISTER SYSTEM 98</span>
        </div>
        <div class="win-title-controls">
          <button class="win-ctrl-btn" title="最小化" onclick="minimizeWin('win-main')">_</button>
          <button class="win-ctrl-btn" title="閉じる" onclick="tryCloseMain()">×</button>
        </div>
      </div>
      <div class="win-body" id="win-main-body"></div>
    </div>

    <!-- System Info Window -->
    <div class="win-window win-outset hidden" id="win-sysinfo" style="width:360px; z-index:21;">
      <div class="win-titlebar" data-win="win-sysinfo">
        <div class="win-title-left"><span>💻</span><span>SISTER SYSTEM INFORMATION</span></div>
        <div class="win-title-controls">
          <button class="win-ctrl-btn" onclick="minimizeWin('win-sysinfo')">_</button>
          <button class="win-ctrl-btn" onclick="closeWin('win-sysinfo')">×</button>
        </div>
      </div>
      <div class="win-body" id="win-sysinfo-body"></div>
    </div>

    <!-- Recycle Bin Window -->
    <div class="win-window win-outset hidden" id="win-bin" style="width:410px; z-index:22;">
      <div class="win-titlebar" data-win="win-bin">
        <div class="win-title-left"><span>🗑️</span><span>ごみ箱</span></div>
        <div class="win-title-controls">
          <button class="win-ctrl-btn" onclick="minimizeWin('win-bin')">_</button>
          <button class="win-ctrl-btn" onclick="closeWin('win-bin')">×</button>
        </div>
      </div>
      <div class="win-body" style="padding:8px;">
        <div style="font-size:12px; margin-bottom:6px; color:#333;" id="bin-desc"></div>
        <div class="file-list win-inset" id="bin-file-list"></div>
      </div>
    </div>

    <!-- Explorer Window (My Computer / My Documents) -->
    <div class="win-window win-outset hidden" id="win-explorer" style="width:390px; z-index:23;">
      <div class="win-titlebar" data-win="win-explorer">
        <div class="win-title-left"><span>📁</span><span id="explorer-title">マイコンピュータ</span></div>
        <div class="win-title-controls">
          <button class="win-ctrl-btn" onclick="minimizeWin('win-explorer')">_</button>
          <button class="win-ctrl-btn" onclick="closeWin('win-explorer')">×</button>
        </div>
      </div>
      <div class="win-body" style="padding:8px;">
        <div style="font-size:12px; margin-bottom:6px; color:#333;" id="explorer-desc"></div>
        <div class="file-list win-inset" id="explorer-list"></div>
      </div>
    </div>

    <!-- Notepad Window -->
    <div class="win-window win-outset hidden" id="win-notepad" style="width:470px; z-index:25;">
      <div class="win-titlebar" data-win="win-notepad">
        <div class="win-title-left"><span>📝</span><span id="notepad-title">メモ帳</span></div>
        <div class="win-title-controls">
          <button class="win-ctrl-btn" onclick="minimizeWin('win-notepad')">_</button>
          <button class="win-ctrl-btn" onclick="closeNotepad()">×</button>
        </div>
      </div>
      <div class="notepad-menu">
        <span>ファイル(F)</span><span>編集(E)</span><span>検索(S)</span><span>ヘルプ(H)</span>
      </div>
      <div class="win-body" style="padding:6px;">
        <div class="notepad-sheet win-inset" id="notepad-sheet">
          <div class="notepad-text" id="notepad-content"></div>
          <div id="notepad-extra-html"></div>
        </div>
        <div id="notepad-actions" style="margin-top:8px; display:flex; justify-content:space-between; gap:8px; flex-wrap:wrap;"></div>
      </div>
    </div>
  </div>

  <!-- Start Menu -->
  <div class="win-outset" id="start-menu">
    <div class="start-sidebar">SisterSystem 98</div>
    <div class="start-items">
      <div class="start-item" onclick="openMainApp(); toggleStartMenu(false);">🖥️ SISTER SYSTEM 98</div>
      <div class="start-item" onclick="openMyComputer(); toggleStartMenu(false);">💻 マイコンピュータ</div>
      <div class="start-item" onclick="openMyDocuments(); toggleStartMenu(false);">📁 マイドキュメント</div>
      <div class="start-item" onclick="openRecycleBin(); toggleStartMenu(false);">🗑️ ごみ箱</div>
      <div class="start-item" onclick="openSystemInfo(); toggleStartMenu(false);">ℹ️ システム情報</div>
      <div class="start-item" id="start-important-item" style="display:none;" onclick="openImportantTxt(); toggleStartMenu(false);">📝 重要.txt (NEW)</div>
      <div class="start-item" id="start-gift-item" style="display:none;" onclick="openGiftTxt(); toggleStartMenu(false);">🎁 プレゼント.txt (NEW)</div>
      <div class="start-sep"></div>
      <div class="start-item" onclick="toggleMute(); toggleStartMenu(false);">🔊 音声ミュート切替</div>
      <div class="start-item" onclick="startMenuShutdown(); toggleStartMenu(false);">🔌 シャットダウン...</div>
    </div>
  </div>

  <!-- Taskbar -->
  <div id="taskbar">
    <button class="win-btn" id="start-btn" onclick="toggleStartMenu()">
      <span style="font-size:14px;">🪟</span> スタート
    </button>
    <div id="taskbar-tasks"></div>
    <div id="tray">
      <div style="display:flex; align-items:center; gap:4px;">
        <span id="mute-icon" style="cursor:pointer;" title="ミュート切替" onclick="toggleMute()">🔊</span>
        <input type="range" id="vol-slider" min="0" max="100" value="55" title="音量調整">
      </div>
      <span id="tray-clock">12:08</span>
    </div>
  </div>
</div>

<!-- STAGE 5: BSOD OVERLAY -->
<div id="bsod-overlay">
  <div class="bsod-box" id="bsod-content"></div>
</div>

<!-- MODAL DIALOG -->
<div id="modal-backdrop">
  <div class="win-outset modal-win">
    <div class="win-titlebar" style="cursor:default;">
      <div class="win-title-left"><span id="modal-title">システム警告</span></div>
      <div class="win-title-controls">
        <button class="win-ctrl-btn" onclick="closeModal()">×</button>
      </div>
    </div>
    <div class="win-body">
      <div class="modal-content">
        <div id="modal-icon" style="font-size:28px; flex-shrink:0;">⚠️</div>
        <div id="modal-msg" style="white-space:pre-wrap; word-break:break-word;"></div>
      </div>
      <div class="modal-actions" id="modal-actions"></div>
    </div>
  </div>
</div>

<!-- 27ツナ TOAST (2回目) -->
<div id="tuna-toast" onclick="hideTunaToast()"></div>

<!-- FINAL SHUTDOWN SCREEN -->
<div id="end-screen">
  <div style="font-size:18px; margin-bottom:16px;" id="end-sub">正常に終了しました。<br>また作ったら遊んでください。</div>
  <div style="font-size:26px; font-weight:bold; color:#ffffff; letter-spacing:1px; margin-bottom:8px;">THANK YOU FOR PLAYING!</div>
  <div style="font-size:18px; color:#00ffff; margin-bottom:28px;">SISTER AUTHENTICATION SYSTEM 98</div>
  <button class="win-btn" onclick="restartAllGame()">もう一度最初から遊ぶ</button>
</div>

<script>
// ★ここに実際のAmazonギフトカード番号を入れてください★
const AMAZON_GIFT_CODE = "FQA7-7GYDPR-39C5";
const AMAZON_REDEEM_URL = "https://www.amazon.co.jp/gc/redeem";

// ==========================================
// 0. AUDIO ENGINE (Web Audio API)
// ==========================================
const AudioSys = {
  ctx: null,
  noiseBuf: null,
  volume: 0.55,
  muted: false,
  bgmTimer: null,
  bgmMode: "none",
  bgmStep: 0,
  mechTimer: null,

  init() {
    if (!this.ctx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (AC) {
        this.ctx = new AC();
        const sampleRate = this.ctx.sampleRate;
        const length = Math.floor(sampleRate * 0.08);
        this.noiseBuf = this.ctx.createBuffer(1, length, sampleRate);
        const data = this.noiseBuf.getChannelData(0);
        for (let i = 0; i < length; i++) {
          data[i] = Math.random() * 2 - 1;
        }
      }
    }
    if (this.ctx && this.ctx.state === "suspended") {
      this.ctx.resume().catch(() => {});
    }
  },

  getGain() {
    return this.muted ? 0 : this.volume * 0.25;
  },

  tone(freq, dur = 0.08, type = "square", delay = 0, volMul = 1) {
    this.init();
    if (!this.ctx || this.muted || this.volume <= 0) return;
    const now = this.ctx.currentTime + delay;
    const osc = this.ctx.createOscillator();
    const gain = this.ctx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, now);
    const g = this.getGain() * volMul;
    gain.gain.setValueAtTime(g, now);
    gain.gain.exponentialRampToValueAtTime(0.001, now + dur);
    osc.connect(gain);
    gain.connect(this.ctx.destination);
    osc.start(now);
    osc.stop(now + dur + 0.02);
  },

  playDiskSeek(intensity = 1) {
    this.init();
    if (!this.ctx || !this.noiseBuf || this.muted || this.volume <= 0) return;
    const now = this.ctx.currentTime;

    const src = this.ctx.createBufferSource();
    src.buffer = this.noiseBuf;
    const filter = this.ctx.createBiquadFilter();
    filter.type = "bandpass";
    filter.frequency.setValueAtTime(1400 + Math.random() * 1400, now);
    filter.Q.setValueAtTime(2.5, now);

    const ng = this.ctx.createGain();
    const g = this.getGain() * 0.65 * intensity;
    ng.gain.setValueAtTime(g, now);
    ng.gain.exponentialRampToValueAtTime(0.001, now + 0.032);

    src.connect(filter);
    filter.connect(ng);
    ng.connect(this.ctx.destination);
    src.start(now);
    src.stop(now + 0.035);

    const osc = this.ctx.createOscillator();
    const og = this.ctx.createGain();
    osc.type = "triangle";
    osc.frequency.setValueAtTime(140 + Math.random() * 90, now);
    og.gain.setValueAtTime(this.getGain() * 0.45 * intensity, now);
    og.gain.exponentialRampToValueAtTime(0.001, now + 0.022);
    osc.connect(og);
    og.connect(this.ctx.destination);
    osc.start(now);
    osc.stop(now + 0.025);
  },

  startLoadingMechSound() {
    this.stopLoadingMechSound();
    const scheduleNext = () => {
      if (state.phase !== "bios" && state.phase !== "loading") {
        this.stopLoadingMechSound();
        return;
      }
      this.playDiskSeek(0.8 + Math.random() * 0.4);
      if (Math.random() < 0.45) {
        setTimeout(() => {
          if (state.phase === "bios" || state.phase === "loading") {
            this.playDiskSeek(0.6);
          }
        }, 55);
      }
      const nextMs = 150 + Math.random() * 240;
      this.mechTimer = setTimeout(scheduleNext, nextMs);
    };
    this.mechTimer = setTimeout(scheduleNext, 120);
  },

  stopLoadingMechSound() {
    if (this.mechTimer) {
      clearTimeout(this.mechTimer);
      this.mechTimer = null;
    }
  },

  playClick() { this.tone(880, 0.035, "square", 0, 0.5); },
  playOk() { this.tone(523.25, 0.07, "square", 0, 0.7); this.tone(659.25, 0.1, "square", 0.07, 0.7); },
  playError() { this.tone(180, 0.14, "sawtooth", 0, 0.8); this.tone(140, 0.2, "sawtooth", 0.14, 0.8); },
  playPowerOn() {
    this.playDiskSeek(1.4);
    this.tone(95, 0.35, "sawtooth", 0.03, 0.45);
    this.tone(1000, 0.14, "square", 0.28, 0.7);
  },
  playStartup() {
    const notes = [392, 493.88, 587.33, 783.99];
    notes.forEach((n, i) => this.tone(n, 0.28, "triangle", i * 0.11, 0.9));
  },

  startBgm(mode) {
    if (this.bgmMode === mode) return;
    this.stopBgm();
    this.bgmMode = mode;
    if (mode === "none") return;
    this.bgmStep = 0;

    const retroNotes = [261.63, 329.63, 392, 329.63, 293.66, 349.23, 440, 349.23];
    const gentleNotes = [392, 440, 493.88, 587.33, 523.25, 493.88, 440, 392];
    const errorNotes = [220.00, 261.63, 311.13, 261.63, 207.65, 246.94, 293.66, 246.94];

    const intervalMs = mode === "gentle" ? 520 : mode === "error" ? 240 : 380;
    this.bgmTimer = setInterval(() => {
      if (this.muted || this.volume <= 0 || !this.ctx || this.ctx.state !== "running") return;
      if (mode === "error") {
        const f = errorNotes[this.bgmStep % errorNotes.length];
        this.tone(f, 0.11, "square", 0, 0.11);
        if (this.bgmStep % 4 === 0) {
          this.tone(110, 0.16, "sawtooth", 0, 0.09);
        }
      } else {
        const arr = mode === "gentle" ? gentleNotes : retroNotes;
        const f = arr[this.bgmStep % arr.length];
        this.tone(f, mode === "gentle" ? 0.38 : 0.16, "triangle", 0, 0.22);
      }
      this.bgmStep++;
    }, intervalMs);
  },

  stopBgm() {
    if (this.bgmTimer) {
      clearInterval(this.bgmTimer);
      this.bgmTimer = null;
    }
    this.bgmMode = "none";
  }
};

document.getElementById("vol-slider").addEventListener("input", (e) => {
  AudioSys.volume = Number(e.target.value) / 100;
  if (AudioSys.volume > 0 && AudioSys.muted) AudioSys.muted = false;
  updateAudioUI();
});

function toggleMute() {
  AudioSys.init();
  AudioSys.muted = !AudioSys.muted;
  updateAudioUI();
}

function updateAudioUI() {
  const icon = document.getElementById("mute-icon");
  const slider = document.getElementById("vol-slider");
  const preBtn = document.getElementById("pre-audio-ctrl");
  if (AudioSys.muted || AudioSys.volume === 0) {
    icon.textContent = "🔇";
    preBtn.textContent = "🔇 ミュート中";
  } else if (AudioSys.volume < 0.4) {
    icon.textContent = "🔈";
    preBtn.textContent = "🔈 音声ON";
  } else {
    icon.textContent = "🔊";
    preBtn.textContent = "🔊 音声ON";
  }
  slider.value = Math.round(AudioSys.volume * 100);
}

function toHalfWidth(str) {
  return String(str).replace(/[０-９]/g, s => String.fromCharCode(s.charCodeAt(0) - 0xFEE0));
}

// ==========================================
// 1. GLOBAL STATE & CLEANUP
// ==========================================
const state = {
  phase: "notice", // notice | power | bios | loading | login | desktop
  stage: 2,        // 2:boot popup, 3:personal info, 4:compatibility, 5:error, 6:task center, 7:final exam, 8:admin, 9:authenticated
  mainOpenedOnce: false,
  authenticated: false,
  importantOpened: false,
  giftOpened: false,
  topZ: 30,
  windows: {
    "win-main": { open: false, minimized: false, title: "SISTER SYSTEM 98" },
    "win-sysinfo": { open: false, minimized: false, title: "システム情報" },
    "win-bin": { open: false, minimized: false, title: "ごみ箱" },
    "win-explorer": { open: false, minimized: false, title: "マイコンピュータ" },
    "win-notepad": { open: false, minimized: false, title: "メモ帳" }
  },
  loginFails: 0,
  s3Step: 0,
  s3Answers: {},
  s4Step: 1,
  s4Q1Dodges: 0,
  s6Task: 1,
  s7Step: 1,
  s7BtnDodges: 0,
  s8Fails: 0,
  tunaShownSecond: false
};

let seqTimers = [];
let stageTimers = [];
let typewriterTimer = null;
let powerLock = false;

function regSeqTimer(id) {
  seqTimers.push(id);
  return id;
}

function clearSeqTimers() {
  seqTimers.forEach(id => { clearTimeout(id); clearInterval(id); });
  seqTimers = [];
  AudioSys.stopLoadingMechSound();
}

function regStageTimer(id) {
  stageTimers.push(id);
  return id;
}

function clearStageTimers() {
  stageTimers.forEach(id => { clearTimeout(id); clearInterval(id); });
  stageTimers = [];
}

function clearTypewriter() {
  if (typewriterTimer) {
    clearTimeout(typewriterTimer);
    typewriterTimer = null;
  }
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

// ==========================================
// 2. RETRO PIXEL SVG ICONS
// ==========================================
function renderIcons() {
  document.getElementById("icon-mycomp-svg").innerHTML = `
    <svg width="36" height="36" viewBox="0 0 32 32">
      <rect x="4" y="4" width="24" height="17" fill="#dfdfdf" stroke="#000" stroke-width="2"/>
      <rect x="7" y="7" width="18" height="11" fill="#008080"/>
      <rect x="10" y="21" width="12" height="3" fill="#808080" stroke="#000" stroke-width="1"/>
      <rect x="4" y="24" width="24" height="5" fill="#c0c0c0" stroke="#000" stroke-width="1.5"/>
      <rect x="21" y="26" width="4" height="1.5" fill="#00ff00"/>
    </svg>`;
  document.getElementById("icon-mydoc-svg").innerHTML = `
    <svg width="36" height="36" viewBox="0 0 32 32">
      <path d="M4 8 L12 8 L15 11 L28 11 L28 26 L4 26 Z" fill="#ffd43b" stroke="#000" stroke-width="2"/>
      <rect x="7" y="14" width="18" height="9" fill="#ffffff" stroke="#808080" stroke-width="1"/>
    </svg>`;
  document.getElementById("icon-bin-svg").innerHTML = `
    <svg width="36" height="36" viewBox="0 0 32 32">
      <rect x="7" y="8" width="18" height="20" fill="#dfdfdf" stroke="#000" stroke-width="2"/>
      <rect x="5" y="5" width="22" height="4" fill="#c0c0c0" stroke="#000" stroke-width="1.5"/>
      <rect x="12" y="2" width="8" height="3" fill="#808080" stroke="#000" stroke-width="1"/>
      <line x1="12" y1="11" x2="12" y2="25" stroke="#808080" stroke-width="2"/>
      <line x1="16" y1="11" x2="16" y2="25" stroke="#808080" stroke-width="2"/>
      <line x1="20" y1="11" x2="20" y2="25" stroke="#808080" stroke-width="2"/>
    </svg>`;
  document.getElementById("icon-main-svg").innerHTML = `
    <svg width="36" height="36" viewBox="0 0 32 32">
      <rect x="3" y="4" width="26" height="20" fill="#c0c0c0" stroke="#000" stroke-width="2"/>
      <rect x="6" y="7" width="20" height="14" fill="#000080"/>
      <rect x="9" y="10" width="14" height="2" fill="#00ffff"/>
      <rect x="9" y="14" width="10" height="2" fill="#ffff00"/>
      <rect x="11" y="24" width="10" height="3" fill="#808080" stroke="#000" stroke-width="1"/>
      <rect x="7" y="27" width="18" height="3" fill="#c0c0c0" stroke="#000" stroke-width="1"/>
    </svg>`;
  document.getElementById("icon-sys-svg").innerHTML = `
    <svg width="36" height="36" viewBox="0 0 32 32">
      <rect x="4" y="4" width="24" height="24" fill="#dfdfdf" stroke="#000" stroke-width="2"/>
      <rect x="4" y="4" width="24" height="6" fill="#000080"/>
      <circle cx="16" cy="18" r="6" fill="#008080" stroke="#000" stroke-width="1.5"/>
      <rect x="15" y="14" width="2" height="5" fill="#fff"/>
      <rect x="15" y="20" width="2" height="2" fill="#fff"/>
    </svg>`;
  document.getElementById("icon-txt-svg").innerHTML = `
    <svg width="36" height="36" viewBox="0 0 32 32">
      <polygon points="6,3 21,3 26,8 26,29 6,29" fill="#ffffff" stroke="#000" stroke-width="2"/>
      <polygon points="21,3 21,8 26,8" fill="#c0c0c0" stroke="#000" stroke-width="1"/>
      <line x1="10" y1="13" x2="22" y2="13" stroke="#000080" stroke-width="2"/>
      <line x1="10" y1="18" x2="22" y2="18" stroke="#000080" stroke-width="2"/>
      <line x1="10" y1="23" x2="18" y2="23" stroke="#cc0000" stroke-width="2"/>
    </svg>`;
  document.getElementById("icon-gift-svg").innerHTML = `
    <svg width="36" height="36" viewBox="0 0 32 32">
      <rect x="5" y="13" width="22" height="15" fill="#ffd43b" stroke="#000" stroke-width="2"/>
      <rect x="3" y="9" width="26" height="5" fill="#ffec99" stroke="#000" stroke-width="2"/>
      <rect x="14" y="9" width="4" height="19" fill="#ff3b30" stroke="#000" stroke-width="1"/>
      <rect x="5" y="17" width="22" height="3" fill="#ff3b30" stroke="#000" stroke-width="1"/>
      <circle cx="12" cy="6" r="3" fill="#ff3b30" stroke="#000" stroke-width="1.5"/>
      <circle cx="20" cy="6" r="3" fill="#ff3b30" stroke="#000" stroke-width="1.5"/>
    </svg>`;
}
renderIcons();

// ==========================================
// 3. NOTICE -> POWER -> BIOS -> LOADING -> LOGIN FLOW
// ==========================================
function runNoticeSequence() {
  clearSeqTimers();
  state.phase = "notice";
  powerLock = false;

  const ns = document.getElementById("notice-screen");
  const l1 = document.getElementById("nl-1");
  const l2 = document.getElementById("nl-2");
  const l3 = document.getElementById("nl-3");

  document.getElementById("pre-audio-ctrl").style.display = "none";
  ns.classList.remove("fade-out");
  ns.style.display = "flex";
  l1.classList.remove("visible");
  l2.classList.remove("visible");
  l3.classList.remove("visible");

  regSeqTimer(setTimeout(() => l1.classList.add("visible"), 400));
  regSeqTimer(setTimeout(() => l2.classList.add("visible"), 1500));
  regSeqTimer(setTimeout(() => l3.classList.add("visible"), 2600));

  regSeqTimer(setTimeout(() => ns.classList.add("fade-out"), 5200));

  regSeqTimer(setTimeout(() => {
    ns.style.display = "none";
    showPowerScreen();
  }, 6400));
}

function showPowerScreen() {
  clearSeqTimers();
  state.phase = "power";
  powerLock = false;
  document.getElementById("power-led").classList.remove("on");
  document.getElementById("power-screen").style.display = "flex";
  document.getElementById("pre-audio-ctrl").style.display = "flex";
}

document.getElementById("power-btn").onclick = () => {
  if (state.phase !== "power" || powerLock) return;
  powerLock = true;
  AudioSys.init();
  AudioSys.playPowerOn();
  document.getElementById("power-led").classList.add("on");

  regSeqTimer(setTimeout(() => {
    document.getElementById("power-screen").style.display = "none";
    runBiosSequence();
  }, 450));
};

function runBiosSequence() {
  clearSeqTimers();
  state.phase = "bios";
  const bios = document.getElementById("bios-screen");
  bios.textContent = "";
  bios.style.display = "block";
  AudioSys.startLoadingMechSound();

  const lines = [
    { t: 150, txt: "Phoenix BIOS System\nCopyright (C) 1998\n\n" },
    { t: 550, txt: "CPU: Sister Processor 98\n" },
    { t: 950, txt: "Memory Test: 640K OK\n" },
    { t: 1350, txt: "Detecting Primary Master...\n" },
    { t: 1750, txt: "Detecting Secondary Master...\n" },
    { t: 2150, txt: "Keyboard............... OK\n" },
    { t: 2450, txt: "Mouse.................. OK\n" },
    { t: 2750, txt: "Hard Disk.............. OK\n\n" },
    { t: 3250, txt: "Sister Database........ FOUND\n" },
    { t: 3650, txt: "Birthday Data.......... FOUND\n\n" },
    { t: 4300, txt: "Starting Windows 98...\n" }
  ];

  lines.forEach(item => {
    regSeqTimer(setTimeout(() => {
      if (state.phase !== "bios") return;
      bios.textContent += item.txt;
      bios.scrollTop = bios.scrollHeight;
      AudioSys.playDiskSeek(0.7);
    }, item.t));
  });

  regSeqTimer(setTimeout(() => {
    if (state.phase !== "bios") return;
    bios.style.display = "none";
    runRetroLoading();
  }, 5300));
}

function runRetroLoading() {
  clearSeqTimers();
  state.phase = "loading";
  const screen = document.getElementById("loading-screen");
  const msgEl = document.getElementById("loading-msg");
  const barEl = document.getElementById("loading-bar");
  const bottomEl = document.getElementById("loading-bottom");

  screen.style.display = "flex";
  barEl.style.width = "0%";
  msgEl.textContent = "Starting...";
  bottomEl.textContent = "Loading...";
  AudioSys.startLoadingMechSound();

  const steps = [
    { t: 350,  pct: 14, msg: "Loading system files..." },
    { t: 1100, pct: 32, msg: "Loading sister database..." },
    { t: 1950, pct: 48, msg: "Loading birthday data..." },
    { t: 2800, pct: 64, msg: "Loading unnecessary files...", flicker: true },
    { t: 3750, pct: 82, msg: "Checking sister compatibility..." },
    { t: 4650, pct: 95, msg: "Preparing completely useless tests..." },
    { t: 5450, pct: 100, msg: "SYSTEM READY", bottom: "SYSTEM READY", ready: true }
  ];

  steps.forEach(st => {
    regSeqTimer(setTimeout(() => {
      if (state.phase !== "loading") return;
      msgEl.textContent = st.msg;
      barEl.style.width = st.pct + "%";
      if (st.bottom) bottomEl.textContent = st.bottom;
      if (st.ready) {
        AudioSys.stopLoadingMechSound();
        AudioSys.playOk();
      } else {
        AudioSys.playDiskSeek(1.1);
      }
      if (st.flicker) {
        screen.classList.add("loading-flicker");
        setTimeout(() => screen.classList.remove("loading-flicker"), 300);
      }
    }, st.t));
  });

  regSeqTimer(setTimeout(() => {
    if (state.phase !== "loading") return;
    AudioSys.stopLoadingMechSound();
    screen.style.display = "none";
    AudioSys.playStartup();
    showLoginScreen();
  }, 6350));
}

// ==========================================
// 6. STAGE 1: LOGIN SYSTEM
// ==========================================
function showLoginScreen() {
  clearSeqTimers();
  state.phase = "login";
  state.loginFails = 0;

  const ls = document.getElementById("login-screen");
  const idInput = document.getElementById("login-id");
  const pwInput = document.getElementById("login-pw");
  const msgEl = document.getElementById("login-msg");
  const hintBtn = document.getElementById("login-hint-btn");
  const hintBox = document.getElementById("login-hint-box");
  const submitBtn = document.getElementById("login-submit-btn");

  idInput.value = "";
  pwInput.value = "";
  idInput.disabled = false;
  pwInput.disabled = false;
  submitBtn.disabled = false;
  msgEl.textContent = "";
  msgEl.style.color = "#000";
  hintBtn.style.display = "none";
  hintBox.style.display = "none";
  hintBox.innerHTML = "";

  ls.style.display = "flex";
  document.getElementById("pre-audio-ctrl").style.display = "flex";
  idInput.focus();
}

function attemptLogin() {
  const idVal = document.getElementById("login-id").value.trim();
  const pwVal = toHalfWidth(document.getElementById("login-pw").value.trim());
  const msgEl = document.getElementById("login-msg");
  const hintBtn = document.getElementById("login-hint-btn");

  if (idVal === "げんけいりゅう" && pwVal === "20190314") {
    AudioSys.playOk();
    document.getElementById("login-id").disabled = true;
    document.getElementById("login-pw").disabled = true;
    document.getElementById("login-submit-btn").disabled = true;
    msgEl.style.color = "#007700";
    msgEl.style.fontWeight = "bold";
    msgEl.innerHTML = "ログインに成功しました。<br>ようこそ、お姉様。";

    regSeqTimer(setTimeout(() => {
      document.getElementById("login-screen").style.display = "none";
      document.getElementById("pre-audio-ctrl").style.display = "none";
      enterDesktop();
    }, 1300));
  } else {
    AudioSys.playError();
    state.loginFails++;
    msgEl.style.color = "#cc0000";
    msgEl.style.fontWeight = "bold";
    msgEl.innerHTML = "ログインに失敗しました。<br>IDまたはパスワードが正しくありません。";
    hintBtn.style.display = "inline-flex";
  }
}

document.getElementById("login-submit-btn").onclick = attemptLogin;
document.getElementById("login-id").onkeydown = (e) => { if (e.key === "Enter") attemptLogin(); };
document.getElementById("login-pw").onkeydown = (e) => { if (e.key === "Enter") attemptLogin(); };

document.getElementById("login-hint-btn").onclick = () => {
  AudioSys.playClick();
  const box = document.getElementById("login-hint-box");
  box.style.display = "block";
  box.innerHTML = `
    <div style="background:#ffffe1; border:1px solid #808080; padding:6px 8px; font-size:12px; line-height:1.5;">
      <b>ヒント1（ID）：</b><br>我が家のチビ介の名前フルネーム（ひらがな）<br>
      <b>ヒント2（PASSWORD）：</b><br>奴の誕生日（2019〇〇〇〇）
    </div>
  `;
};

function enterDesktop() {
  state.phase = "desktop";
  state.stage = 2;
  state.mainOpenedOnce = false;
  document.getElementById("desktop").style.display = "flex";
  document.getElementById("sister-start-badge").style.display = "inline-block";
  AudioSys.startBgm("retro");
  renderTaskbar();
}

// ==========================================
// 4. WINDOW MANAGER & TASKBAR
// ==========================================
function centerWindow(winId) {
  const el = document.getElementById(winId);
  const area = document.getElementById("desktop-area");
  const aw = area.clientWidth;
  const ah = area.clientHeight;
  const baseW = winId === "win-main" ? 510 : winId === "win-notepad" ? 470 : winId === "win-bin" ? 410 : 370;
  const w = Math.min(baseW, aw - 12);
  el.style.width = w + "px";
  const h = Math.min(el.offsetHeight || 360, ah - 12);
  let left = Math.max(6, Math.floor((aw - w) / 2));
  let top = Math.max(8, Math.floor((ah - h) * (winId === "win-main" ? 0.25 : 0.42)));
  if (winId === "win-sysinfo") { left = Math.min(aw - w - 6, left + 22); top = Math.min(ah - h - 6, top + 18); }
  if (winId === "win-bin" || winId === "win-explorer") { left = Math.max(6, left - 18); top = Math.min(ah - h - 6, top + 14); }
  el.style.left = left + "px";
  el.style.top = top + "px";
}

function openWin(winId) {
  const el = document.getElementById(winId);
  state.windows[winId].open = true;
  state.windows[winId].minimized = false;
  el.classList.remove("hidden");
  focusWin(winId);
  if (!el.dataset.positioned) {
    centerWindow(winId);
    el.dataset.positioned = "1";
  } else {
    clampWindow(el);
  }
  renderTaskbar();
}

function closeWin(winId) {
  AudioSys.playClick();
  state.windows[winId].open = false;
  state.windows[winId].minimized = false;
  document.getElementById(winId).classList.add("hidden");
  renderTaskbar();
}

function minimizeWin(winId) {
  AudioSys.playClick();
  state.windows[winId].minimized = true;
  document.getElementById(winId).classList.add("hidden");
  renderTaskbar();
}

function focusWin(winId) {
  state.topZ++;
  const el = document.getElementById(winId);
  el.style.zIndex = state.topZ;
  document.querySelectorAll(".win-titlebar").forEach(tb => {
    if (tb.dataset.win === winId) tb.classList.remove("inactive");
    else if (tb.dataset.win) tb.classList.add("inactive");
  });
  renderTaskbar();
}

function clampWindow(el) {
  const area = document.getElementById("desktop-area");
  const maxL = Math.max(4, area.clientWidth - el.offsetWidth - 4);
  const maxT = Math.max(4, area.clientHeight - el.offsetHeight - 4);
  let l = parseInt(el.style.left || "10", 10);
  let t = parseInt(el.style.top || "10", 10);
  if (l > maxL) l = maxL;
  if (t > maxT) t = maxT;
  if (l < 4) l = 4;
  if (t < 4) t = 4;
  el.style.left = l + "px";
  el.style.top = t + "px";
}

window.addEventListener("resize", () => {
  Object.keys(state.windows).forEach(id => {
    const el = document.getElementById(id);
    if (!el.classList.contains("hidden")) {
      centerWindow(id);
    }
  });
});

function renderTaskbar() {
  const container = document.getElementById("taskbar-tasks");
  container.innerHTML = "";
  let highestZ = -1;
  let activeId = null;
  Object.keys(state.windows).forEach(id => {
    if (state.windows[id].open && !state.windows[id].minimized) {
      const z = parseInt(document.getElementById(id).style.zIndex || "0", 10);
      if (z > highestZ) { highestZ = z; activeId = id; }
    }
  });

  Object.keys(state.windows).forEach(id => {
    const w = state.windows[id];
    if (!w.open) return;
    const btn = document.createElement("button");
    btn.className = "task-item" + (id === activeId ? " active" : "");
    btn.textContent = w.title;
    btn.onclick = () => {
      AudioSys.playClick();
      if (w.minimized) {
        w.minimized = false;
        document.getElementById(id).classList.remove("hidden");
        focusWin(id);
      } else if (id === activeId) {
        minimizeWin(id);
      } else {
        focusWin(id);
      }
    };
    container.appendChild(btn);
  });
}

// Dragging Support
document.querySelectorAll(".win-titlebar[data-win]").forEach(tb => {
  let dragging = false, startX = 0, startY = 0, origL = 0, origT = 0;
  const winId = tb.dataset.win;
  const el = document.getElementById(winId);

  const onDown = (e) => {
    if (e.target.closest(".win-ctrl-btn")) return;
    focusWin(winId);
    dragging = true;
    const pt = e.touches ? e.touches[0] : e;
    startX = pt.clientX;
    startY = pt.clientY;
    origL = parseInt(el.style.left || "0", 10);
    origT = parseInt(el.style.top || "0", 10);
  };

  const onMove = (e) => {
    if (!dragging) return;
    const pt = e.touches ? e.touches[0] : e;
    el.style.left = (origL + pt.clientX - startX) + "px";
    el.style.top = (origT + pt.clientY - startY) + "px";
    clampWindow(el);
  };

  const onUp = () => { dragging = false; };

  tb.addEventListener("mousedown", onDown);
  window.addEventListener("mousemove", onMove);
  window.addEventListener("mouseup", onUp);
  tb.addEventListener("touchstart", onDown, { passive: true });
  window.addEventListener("touchmove", onMove, { passive: true });
  window.addEventListener("touchend", onUp);
});

document.querySelectorAll(".win-window").forEach(w => {
  w.addEventListener("mousedown", () => focusWin(w.id));
});

function toggleStartMenu(force) {
  AudioSys.playClick();
  const menu = document.getElementById("start-menu");
  if (typeof force === "boolean") menu.classList.toggle("open", force);
  else menu.classList.toggle("open");
}

document.addEventListener("click", (e) => {
  if (!e.target.closest("#start-menu") && !e.target.closest("#start-btn")) {
    document.getElementById("start-menu").classList.remove("open");
  }
});

setInterval(() => {
  const now = new Date();
  document.getElementById("tray-clock").textContent =
    String(now.getHours()).padStart(2, "0") + ":" + String(now.getMinutes()).padStart(2, "0");
}, 5000);

function showModal({ title = "警告", icon = "⚠️", message = "", buttons = [{ label: "OK", primary: true, onClick: null }] }) {
  document.getElementById("modal-title").textContent = title;
  document.getElementById("modal-icon").textContent = icon;
  document.getElementById("modal-msg").textContent = message;
  const actions = document.getElementById("modal-actions");
  actions.innerHTML = "";
  buttons.forEach(b => {
    const btn = document.createElement("button");
    btn.className = "win-btn" + (b.primary ? " primary" : "");
    btn.textContent = b.label;
    btn.onclick = () => {
      AudioSys.playClick();
      closeModal();
      if (b.onClick) b.onClick();
    };
    actions.appendChild(btn);
  });
  document.getElementById("modal-backdrop").classList.add("open");
}

function closeModal() {
  document.getElementById("modal-backdrop").classList.remove("open");
}

function tryCloseMain() {
  if (state.stage < 9) {
    AudioSys.playError();
    showModal({
      title: "システム警告",
      icon: "🚫",
      message: "本人確認が完了するまで、このウィンドウは閉じられません。\n（最小化「_」は可能です）"
    });
  } else {
    closeWin("win-main");
  }
}

function openMainApp() {
  AudioSys.playClick();
  document.getElementById("sister-start-badge").style.display = "none";
  if (!state.mainOpenedOnce) {
    state.mainOpenedOnce = true;
    goToStage(2);
  } else {
    openWin("win-main");
  }
}

// ==========================================
// 5. STAGE ROUTER
// ==========================================
function setMainTitle(title) {
  state.windows["win-main"].title = title;
  document.getElementById("win-main-title").textContent = title;
  renderTaskbar();
}

function goToStage(n) {
  clearStageTimers();
  state.stage = n;
  const winEl = document.getElementById("win-main");
  const wasPositioned = Boolean(winEl.dataset.positioned);
  openWin("win-main");
  const body = document.getElementById("win-main-body");
  body.scrollTop = 0;

  if (n === 2) renderStage2Welcome();
  else if (n === 3) renderStage3PersonalInfo();
  else if (n === 4) renderStage4Compatibility();
  else if (n === 5) renderStage5SystemError();
  else if (n === 6) renderStage6TaskCenter();
  else if (n === 7) renderStage7FinalExam();
  else if (n === 8) renderStage8AdminAccess();
  else if (n === 9) renderAuthenticatedDesktop();

  if (n !== 9) {
    if (!wasPositioned) {
      centerWindow("win-main");
    } else {
      clampWindow(winEl);
    }
  }
}

// ==========================================
// STAGE 2: SYSTEM BOOT (Desktop Welcome Popup)
// ==========================================
function renderStage2Welcome() {
  setMainTitle("SISTER SYSTEM 98");
  const body = document.getElementById("win-main-body");
  body.innerHTML = `
    <div style="text-align:center; padding:16px 8px;">
      <div style="font-size:38px; margin-bottom:10px;">🖥️</div>
      <div style="font-weight:bold; font-size:16px; color:#000080; margin-bottom:12px;">SISTER SYSTEM 98</div>
      <p style="font-size:14px; line-height:1.75; margin-bottom:22px;">
        お姉ちゃん本人確認システムへようこそ。<br>
        これより本人確認を開始します。
      </p>
      <div style="display:flex; justify-content:center; gap:14px;">
        <button class="win-btn primary" id="btn-s2-go">続行</button>
        <button class="win-btn" id="btn-s2-exit">終了</button>
      </div>
    </div>
  `;
  document.getElementById("btn-s2-go").onclick = () => {
    AudioSys.playOk();
    goToStage(3);
  };
  document.getElementById("btn-s2-exit").onclick = () => {
    AudioSys.playError();
    showModal({
      title: "終了エラー",
      icon: "🛑",
      message: "終了権限がありません。\nあなたはまだ帰れません。"
    });
  };
}

// ==========================================
// STAGE 3: PERSONAL INFORMATION REGISTRATION (一問一答)
// ==========================================
const s3Questions = [
  {
    key: "name",
    label: "1. お名前を入力してください",
    placeholder: "例：山田太郎",
    validate: (v) => v === "厳慧娟" || v === "げんけいえん",
    errMsg: "システムが納得していません。あなたの名前を入力してください。",
    reply: (v) => "厳慧娟さん、知っています。"
  },
  {
    key: "birth",
    label: "2. 生年月日を入力してください（数字8桁）",
    placeholder: "例：20010412",
    validate: (v) => toHalfWidth(v) === "19991208",
    errMsg: "生年月日が一致しません。私の姉の誕生日は「19991208」のはずだわ。",
    reply: (v) => "妹と2日違いじゃないか！？おめでとう🍰"
  },
  {
    key: "age",
    label: "3. 年齢を入力してください",
    placeholder: "例：40",
    validate: (v) => toHalfWidth(v).includes("27"),
    errMsg: "。。。本当に？",
    reply: (v) => "今日で生まれて9855日ですね。",
    dajare: "マグロは好きですか？<br>「2(ツ)7(ナ)」なんつって(´∀｀)"
  },
  {
    key: "food",
    label: "4. 好きな食べ物を教えてください",
    placeholder: "自由に入力してください",
    validate: (v) => v.length > 0,
    errMsg: "何か好きな食べ物を入力してください！（空欄はシステムが許可しません）",
    reply: (v) => `へええ、「${escapeHtml(v)}」ですか。初めて知りました（笑）`
  },
  {
    key: "hobby",
    label: "5. 趣味を教えてください",
    placeholder: "自由に入力してください",
    validate: (v) => v.length > 0,
    errMsg: "趣味を入力してください！（「寝ること」とかでもOKです）",
    reply: (v) => `なるほど、「${escapeHtml(v)}」ですか。まあ覚えておきますよ。`
  }
];

function renderStage3PersonalInfo() {
  setMainTitle("PERSONAL INFORMATION REGISTRATION");
  state.s3Step = 0;
  state.s3Answers = {};
  drawStage3Question();
}

function drawStage3Question() {
  const body = document.getElementById("win-main-body");
  const idx = state.s3Step;
  const q = s3Questions[idx];

  body.innerHTML = `
    <div class="stage-banner">STAGE 3 : PERSONAL INFORMATION REGISTRATION</div>
    <div class="sys-msg">本人確認のため、質問にお答えください。（${idx + 1} / ${s3Questions.length}）</div>
    <div class="form-row">
      <label for="s3-input">${q.label}</label>
      <input class="win-input" id="s3-input" placeholder="${q.placeholder}" autocomplete="off">
    </div>
    <div style="display:flex; justify-content:flex-end; margin-top:8px;">
      <button class="win-btn primary" id="s3-check-btn">回答する</button>
    </div>
    <div id="s3-feedback"></div>
  `;

  const inp = document.getElementById("s3-input");
  const fb = document.getElementById("s3-feedback");
  const checkBtn = document.getElementById("s3-check-btn");
  inp.focus();

  const submit = () => {
    const val = inp.value.trim();
    if (!q.validate(val)) {
      AudioSys.playError();
      fb.innerHTML = `<div class="error-box">${q.errMsg}</div>`;
      return;
    }

    AudioSys.playOk();
    state.s3Answers[q.key] = val;
    inp.disabled = true;
    checkBtn.disabled = true;

    const isLast = idx === s3Questions.length - 1;
    fb.innerHTML = `
      <div class="reply-box"><b>妹のコメント：</b>${q.reply(val)}</div>
      ${q.dajare ? `<div class="dajare-box">${q.dajare}</div>` : ""}
      <div style="text-align:right; margin-top:12px;">
        <button class="win-btn primary" id="s3-next-btn">${isLast ? "適性検査へ進む &gt;&gt;" : "次の質問へ &gt;&gt;"}</button>
      </div>
    `;
    document.getElementById("s3-next-btn").onclick = () => {
      AudioSys.playClick();
      if (isLast) {
        goToStage(4);
      } else {
        state.s3Step++;
        drawStage3Question();
      }
    };
  };

  checkBtn.onclick = submit;
  inp.onkeydown = (e) => { if (e.key === "Enter") submit(); };
}

// ==========================================
// STAGE 4: SISTER COMPATIBILITY TEST (納得いく答えまで進めない)
// ==========================================
function renderStage4Compatibility() {
  setMainTitle("SISTER COMPATIBILITY TEST");
  state.s4Step = 1;
  state.s4Q1Dodges = 0;
  drawStage4Question();
}

function drawStage4Question() {
  const body = document.getElementById("win-main-body");
  const step = state.s4Step;

  if (step === 1) {
    body.innerHTML = `
      <div class="stage-banner">STAGE 4 : SISTER COMPATIBILITY TEST</div>
      <div class="sys-msg">あなたが妹にふさわしい姉であるかを検査します。</div>
      <div style="font-weight:bold; margin-bottom:6px;">質問 1 / 5</div>
      <p style="font-size:15px; font-weight:bold;">「妹のことは好きかい？」</p>
      <div class="runaway-area" id="s4-q1-area">
        <button class="win-btn primary" id="s4-q1-yes">はい</button>
        <button class="win-btn" id="s4-q1-no">いいえ</button>
      </div>
      <div id="s4-q1-msg" style="margin-top:8px;"></div>
    `;
    const area = document.getElementById("s4-q1-area");
    const noBtn = document.getElementById("s4-q1-no");
    const msg = document.getElementById("s4-q1-msg");

    const dodge = (e) => {
      if (e && e.type === "touchstart") e.preventDefault();
      state.s4Q1Dodges++;
      AudioSys.playClick();
      noBtn.classList.add("runaway-btn-abs");
      const maxX = Math.max(10, area.clientWidth - noBtn.offsetWidth - 10);
      const maxY = Math.max(10, area.clientHeight - noBtn.offsetHeight - 10);
      noBtn.style.left = Math.floor(Math.random() * maxX) + "px";
      noBtn.style.top = Math.floor(Math.random() * maxY) + "px";
      msg.innerHTML = `<div class="error-box">「いいえ」は逃亡しました。「はい」を押すしかないですね！ツ・ン・デ・レ♡</div>`;
    };

    noBtn.addEventListener("mouseenter", dodge);
    noBtn.addEventListener("touchstart", dodge, { passive: false });
    noBtn.onclick = dodge;

    document.getElementById("s4-q1-yes").onclick = () => {
      AudioSys.playOk();
      state.s4Step = 2;
      drawStage4Question();
    };
  } else if (step === 2) {
    body.innerHTML = `
      <div class="stage-banner">STAGE 4 : SISTER COMPATIBILITY TEST</div>
      <div style="font-weight:bold; margin-bottom:6px;">質問 2 / 5</div>
      <p style="font-size:15px; font-weight:bold;">「あなたの妹は天才かい？」</p>
      <div style="display:flex; gap:10px; margin-top:12px;">
        <button class="win-btn primary" id="s4-q2-yes">はい</button>
        <button class="win-btn" id="s4-q2-no">いいえ</button>
      </div>
      <div id="s4-q2-res"></div>
    `;
    document.getElementById("s4-q2-no").onclick = () => {
      AudioSys.playError();
      document.getElementById("s4-q2-res").innerHTML = `
        <div class="error-box">不適切な回答を検出しました。<br>正しい回答（「はい」）を選択するまで先へ進めません。</div>`;
    };
    document.getElementById("s4-q2-yes").onclick = () => {
      AudioSys.playOk();
      document.getElementById("s4-q2-yes").disabled = true;
      document.getElementById("s4-q2-no").disabled = true;
      document.getElementById("s4-q2-res").innerHTML = `
        <div class="reply-box">実際どうなのかは置いといて、ココでは「はい」が正解です。</div>
        <div style="text-align:right; margin-top:10px;">
          <button class="win-btn primary" onclick="state.s4Step=3; drawStage4Question();">次の質問へ &gt;&gt;</button>
        </div>`;
    };
  } else if (step === 3) {
    body.innerHTML = `
      <div class="stage-banner">STAGE 4 : SISTER COMPATIBILITY TEST</div>
      <div style="font-weight:bold; margin-bottom:6px;">質問 3 / 5</div>
      <p style="font-size:15px; font-weight:bold;">「姉妹喧嘩をしたことがありますか？」</p>
      <div style="display:flex; gap:10px; margin-top:12px;">
        <button class="win-btn" id="s4-q3-aru">ある</button>
        <button class="win-btn primary" id="s4-q3-nai">ない</button>
      </div>
      <div id="s4-q3-res"></div>
    `;
    document.getElementById("s4-q3-aru").onclick = () => {
      AudioSys.playError();
      document.getElementById("s4-q3-res").innerHTML = `
        <div class="error-box">記録と一致しません。姉妹喧嘩履歴：0件<br>記憶を修正して「ない」を選んでください。</div>`;
    };
    document.getElementById("s4-q3-nai").onclick = () => {
      AudioSys.playOk();
      document.getElementById("s4-q3-aru").disabled = true;
      document.getElementById("s4-q3-nai").disabled = true;
      document.getElementById("s4-q3-res").innerHTML = `
        <div class="reply-box">正解です。喧嘩は対等な関係じゃないと起きないらしいです。姉妹喧嘩履歴：0件</div>
        <div style="text-align:right; margin-top:10px;">
          <button class="win-btn primary" onclick="state.s4Step=4; drawStage4Question();">次の質問へ &gt;&gt;</button>
        </div>`;
    };
  } else if (step === 4) {
    body.innerHTML = `
      <div class="stage-banner">STAGE 4 : SISTER COMPATIBILITY TEST</div>
      <div style="font-weight:bold; margin-bottom:6px;">質問 4 / 5</div>
      <p style="font-size:15px; font-weight:bold;">「妹の言うことは絶対ですか？」</p>
      <div style="display:flex; gap:10px; margin-top:12px;">
        <button class="win-btn primary" id="s4-q4-yes">はい</button>
        <button class="win-btn" id="s4-q4-no">いいえ</button>
      </div>
      <div id="s4-q4-res"></div>
    `;
    document.getElementById("s4-q4-no").onclick = () => {
      AudioSys.playError();
      document.getElementById("s4-q4-res").innerHTML = `
        <div class="error-box">システム管理者への反逆を検出しました。<br>素直に「はい」を選びましょう。</div>`;
    };
    document.getElementById("s4-q4-yes").onclick = () => {
      AudioSys.playOk();
      document.getElementById("s4-q4-yes").disabled = true;
      document.getElementById("s4-q4-no").disabled = true;
      document.getElementById("s4-q4-res").innerHTML = `
        <div class="reply-box">素晴らしい従順さです。このシステムの管理者は妹です。</div>
        <div style="text-align:right; margin-top:10px;">
          <button class="win-btn primary" onclick="state.s4Step=5; drawStage4Question();">次の質問へ &gt;&gt;</button>
        </div>`;
    };
  } else if (step === 5) {
    body.innerHTML = `
      <div class="stage-banner">STAGE 4 : SISTER COMPATIBILITY TEST</div>
      <div style="font-weight:bold; margin-bottom:6px;">質問 5 / 5</div>
      <p style="font-size:15px; font-weight:bold;">「お姉ちゃんは世界一優秀ですか？」</p>
      <div style="display:flex; gap:8px; flex-wrap:wrap; margin-top:12px;">
        <button class="win-btn primary s4-q5-opt">はい</button>
        <button class="win-btn s4-q5-opt">もちろん</button>
        <button class="win-btn s4-q5-opt">当然</button>
        <button class="win-btn s4-q5-opt">異議なし</button>
      </div>
      <div id="s4-q5-res"></div>
    `;
    document.querySelectorAll(".s4-q5-opt").forEach(btn => {
      btn.onclick = () => {
        AudioSys.playOk();
        document.querySelectorAll(".s4-q5-opt").forEach(b => b.disabled = true);
        document.getElementById("s4-q5-res").innerHTML = `
          <div class="sys-msg" style="margin-top:14px; background:#e8ffe8; border-color:#008000;">
            <b>検査完了。</b><br>
            あなたは非常に優秀なお姉ちゃんです。<br>
            なお、評価基準は妹が決定しています。
          </div>
          <div style="text-align:right;">
            <button class="win-btn primary" id="s4-finish">次へ進む &gt;&gt;</button>
          </div>`;
        document.getElementById("s4-finish").onclick = () => {
          AudioSys.playError();
          goToStage(5);
        };
      };
    });
  }
}

// ==========================================
// STAGE 5: SYSTEM ERROR (BSOD)
// ==========================================
function renderStage5SystemError() {
  AudioSys.startBgm("error");
  document.getElementById("bsod-overlay").classList.add("active");
  drawBsodMain("");
}

function drawBsodMain(extraMsg) {
  const box = document.getElementById("bsod-content");
  box.innerHTML = `
    <div class="bsod-badge">SISTER WINDOWS 98</div>
    <div class="bsod-title">FATAL ERROR</div>
    <div style="font-size:16px; margin-bottom:18px; color:#ffff00;">ERROR CODE：SIS-404</div>
    <p style="font-size:17px; line-height:1.8; margin-bottom:20px;">
      お姉ちゃんの欠点が見つかりません。
    </p>
    ${extraMsg ? `<div style="background:#000066; border:1px solid #fff; padding:10px; margin-bottom:18px;">${extraMsg}</div>` : ""}
    <div style="display:flex; justify-content:center; gap:12px; flex-wrap:wrap;">
      <button class="bsod-btn" id="bsod-reboot">再起動</button>
      <button class="bsod-btn" id="bsod-repair">修復</button>
      <button class="bsod-btn" id="bsod-ignore">無視する</button>
    </div>
  `;

  document.getElementById("bsod-reboot").onclick = () => {
    AudioSys.playClick();
    AudioSys.stopBgm();
    box.style.opacity = "0";
    regStageTimer(setTimeout(() => {
      box.style.opacity = "1";
      AudioSys.playError();
      AudioSys.startBgm("error");
      drawBsodMain("再起動しました。何も変わりませんでした。");
    }, 550));
  };

  document.getElementById("bsod-repair").onclick = () => {
    AudioSys.playClick();
    box.innerHTML = `
      <div class="bsod-badge">SYSTEM REPAIR</div>
      <div style="font-size:18px; margin-bottom:14px;">システムを修復しています...</div>
      <div style="border:2px solid #fff; height:24px; padding:2px; margin-bottom:10px; background:#000066;">
        <div id="rep-bar" style="height:100%; width:10%; background:#ffffff; transition:width 0.6s;"></div>
      </div>
      <div id="rep-pct" style="font-size:16px; margin-bottom:6px;">99%</div>
      <div id="rep-eta" style="font-size:14px; color:#ffff00;">残り時間：推定9999年</div>
      <div id="rep-done" style="margin-top:16px;"></div>
    `;
    regStageTimer(setTimeout(() => {
      document.getElementById("rep-bar").style.width = "99%";
    }, 80));

    regStageTimer(setTimeout(() => {
      AudioSys.playOk();
      document.getElementById("rep-bar").style.width = "100%";
      document.getElementById("rep-pct").textContent = "100% - 修復完了";
      document.getElementById("rep-eta").textContent = "修復内容：特になし";
      document.getElementById("rep-done").innerHTML = `<button class="bsod-btn" id="rep-next">業務センターへ進む &gt;&gt;</button>`;
      document.getElementById("rep-next").onclick = exitBsod;
    }, 2500));
  };

  document.getElementById("bsod-ignore").onclick = () => {
    AudioSys.playError();
    box.innerHTML = `
      <div class="bsod-badge">SYSTEM NOTICE</div>
      <p style="font-size:18px; margin:24px 0;">無視しないでよ！<br>そっちがその気ならいいもんねーー<br>こっちだって無視してやるんだから！<br>テヘペロ(╹ڡ╹ )</p>
      <button class="bsod-btn" id="ign-back">エラー画面に戻る</button>
    `;
    document.getElementById("ign-back").onclick = () => {
      AudioSys.playClick();
      drawBsodMain("エラーを無視できませんでした。「修復」を押してください。");
    };
  };
}

function exitBsod() {
  AudioSys.playClick();
  AudioSys.startBgm("retro");
  document.getElementById("bsod-overlay").classList.remove("active");
  goToStage(6);
}

// ==========================================
// STAGE 6: TASK CENTER 98 (全7種タスク)
// ==========================================
function renderStage6TaskCenter() {
  setMainTitle("TASK CENTER 98");
  state.s6Task = 1;
  drawTaskCenter();
}

function renderTaskWrapper({ num, name, desc, opHtml }) {
  const body = document.getElementById("win-main-body");
  const pct = Math.round(((num - 1) / 7) * 100);
  body.innerHTML = `
    <div class="stage-banner">STAGE 6 : TASK CENTER 98</div>
    <div class="sys-msg" style="font-size:12px; margin-bottom:8px;">
      本人確認が完了しました。<br>
      認証を続行するには、以下の業務を完了してください。
    </div>
    <div class="task-progress-head">
      <span>TASK ${num} / 7 ： ${name}</span>
      <span>進捗 ${pct}%</span>
    </div>
    <div class="task-progress-track">
      <div class="task-progress-fill" style="width:${pct}%"></div>
    </div>
    <div style="font-weight:bold; font-size:13px; margin-bottom:6px;">${desc}</div>
    <div class="task-op-area" id="task-op-area">${opHtml}</div>
    <div id="task-feedback" style="margin-top:8px;"></div>
    <div style="display:flex; justify-content:space-between; align-items:center; margin-top:10px;">
      <button class="win-btn" id="task-skip-btn" style="font-size:12px;">スキップ</button>
      <div id="task-next-wrap"></div>
    </div>
  `;

  document.getElementById("task-skip-btn").onclick = () => {
    AudioSys.playClick();
    clearStageTimers();
    if (num < 7) {
      state.s6Task = num + 1;
      drawTaskCenter();
    } else {
      goToStage(7);
    }
  };
}

function completeCurrentTask(msgHtml, nextLabel = "次のタスクへ >>") {
  AudioSys.playOk();
  const fb = document.getElementById("task-feedback");
  const nw = document.getElementById("task-next-wrap");
  const skipBtn = document.getElementById("task-skip-btn");
  if (skipBtn) skipBtn.style.display = "none";
  if (fb) fb.innerHTML = `<div class="sys-msg" style="background:#e8ffe8; border-color:#008000; margin-bottom:0;">${msgHtml}</div>`;
  if (nw) {
    nw.innerHTML = `<button class="win-btn primary" id="task-go-next">${nextLabel}</button>`;
    document.getElementById("task-go-next").onclick = () => {
      AudioSys.playClick();
      clearStageTimers();
      if (state.s6Task < 7) {
        state.s6Task++;
        drawTaskCenter();
      } else {
        goToStage(7);
      }
    };
  }
}

function drawTaskCenter() {
  clearStageTimers();
  const t = state.s6Task;
  if (t === 1) task1FileOrg();
  else if (t === 2) task2CleanUp();
  else if (t === 3) task3NumberOrder();
  else if (t === 4) task4QuickSort();
  else if (t === 5) task5FindDiff();
  else if (t === 6) task6MemoryTest();
  else if (t === 7) task7FinalTask();
}

// TASK 1: FILE ORGANIZATION
function task1FileOrg() {
  const files = [
    { id: "img", label: "🖼️ 画像.jpg", target: "img" },
    { id: "doc", label: "📄 文書.txt", target: "doc" },
    { id: "mus", label: "🎵 音楽.mp3", target: "mus" }
  ];
  const folders = [
    { id: "doc", label: "📁 文書フォルダ" },
    { id: "mus", label: "📁 音楽フォルダ" },
    { id: "img", label: "📁 画像フォルダ" }
  ];
  let selectedId = null;
  let movedCount = 0;
  const doneSet = new Set();

  renderTaskWrapper({
    num: 1,
    name: "FILE ORGANIZATION",
    desc: "散らかったファイルを正しいフォルダに移動してください。（ドラッグ＆ドロップ または ファイル→フォルダをタップ）",
    opHtml: `
      <div class="t1-grid">
        <div>
          <div style="font-size:11px; color:#555; margin-bottom:4px;">▼ ファイル（残り <span id="t1-rem">3</span>個）</div>
          <div class="t1-row" id="t1-files"></div>
        </div>
        <div>
          <div style="font-size:11px; color:#555; margin-bottom:4px;">▼ フォルダ（移動先）</div>
          <div class="t1-row" id="t1-folders"></div>
        </div>
      </div>
    `
  });

  const renderItems = () => {
    const fWrap = document.getElementById("t1-files");
    const dWrap = document.getElementById("t1-folders");
    document.getElementById("t1-rem").textContent = 3 - movedCount;
    fWrap.innerHTML = "";
    dWrap.innerHTML = "";

    files.forEach(f => {
      if (doneSet.has(f.id)) return;
      const el = document.createElement("div");
      el.className = "t1-chip" + (selectedId === f.id ? " selected" : "");
      el.textContent = f.label;
      el.draggable = true;
      el.ondragstart = (e) => {
        selectedId = f.id;
        e.dataTransfer.setData("text/plain", f.id);
      };
      el.onclick = () => {
        AudioSys.playClick();
        selectedId = (selectedId === f.id) ? null : f.id;
        renderItems();
      };
      fWrap.appendChild(el);
    });

    folders.forEach(d => {
      const el = document.createElement("div");
      el.className = "t1-folder";
      el.textContent = d.label;
      el.ondragover = (e) => { e.preventDefault(); el.classList.add("drag-over"); };
      el.ondragleave = () => el.classList.remove("drag-over");
      el.ondrop = (e) => {
        e.preventDefault();
        el.classList.remove("drag-over");
        const fid = e.dataTransfer.getData("text/plain") || selectedId;
        tryMove(fid, d.id);
      };
      el.onclick = () => {
        if (!selectedId) {
          document.getElementById("task-feedback").innerHTML = `<div class="reply-box">先に移動したいファイルを選択してください。</div>`;
          return;
        }
        tryMove(selectedId, d.id);
      };
      dWrap.appendChild(el);
    });
  };

  const tryMove = (fid, folderId) => {
    if (!fid) return;
    if (fid === folderId) {
      AudioSys.playOk();
      doneSet.add(fid);
      selectedId = null;
      movedCount++;
      document.getElementById("task-feedback").innerHTML = "";
      renderItems();
      if (movedCount === 3) {
        completeCurrentTask("ファイル整理完了。<br>これでデスクトップも少しは綺麗になりました。");
      }
    } else {
      AudioSys.playError();
      document.getElementById("task-feedback").innerHTML = `<div class="error-box">違うフォルダです！ファイルの種類を確認してください。</div>`;
    }
  };

  renderItems();
}

// TASK 2: CLEAN UP SYSTEM
function task2CleanUp() {
  const items = [
    { id: "f1", name: "絶対に使わない.txt", junk: true },
    { id: "f2", name: "妹の写真.jpg", junk: false },
    { id: "f3", name: "謎のファイル.tmp", junk: true },
    { id: "f4", name: "重要ではないファイル.txt", junk: true }
  ];
  let deleted = 0;

  renderTaskWrapper({
    num: 2,
    name: "CLEAN UP SYSTEM",
    desc: "不要なファイルを削除してください。（大切なファイルは削除しないでください）",
    opHtml: `
      <div class="t2-files" id="t2-list"></div>
      <div style="text-align:center; padding:8px; background:#e8e8e8; border:1px dashed #666; font-size:12px;">
        🗑️ ごみ箱（削除した不要ファイル：<b id="t2-cnt">0</b> / 3）
      </div>
    `
  });

  const listEl = document.getElementById("t2-list");
  items.forEach(it => {
    const el = document.createElement("div");
    el.className = "t2-file";
    el.innerHTML = `<div style="font-size:22px;">${it.junk ? "📄" : "🖼️"}</div><div>${it.name}</div>`;
    el.onclick = () => {
      if (deleted >= 3) return;
      if (it.junk) {
        AudioSys.playOk();
        el.classList.add("deleted");
        deleted++;
        document.getElementById("t2-cnt").textContent = deleted;
        document.getElementById("task-feedback").innerHTML = "";
        if (deleted === 3) {
          completeCurrentTask("不要ファイルを削除しました。<br>容量が0.0001MB増えました。");
        }
      } else {
        AudioSys.playError();
        document.getElementById("task-feedback").innerHTML = `<div class="error-box">警告：それは大切なファイルです。</div>`;
      }
    };
    listEl.appendChild(el);
  });
}

// TASK 3: NUMBER ORDER
function task3NumberOrder() {
  renderTaskWrapper({
    num: 3,
    name: "NUMBER ORDER",
    desc: "数字を小さい順にクリックしてください。（1 → 2 → 3 → 4 → 5）",
    opHtml: `<div class="t3-arena" id="t3-arena"></div>`
  });

  let nextNum = 1;
  const zones = [
    { x: 10, y: 15 }, { x: 35, y: 55 }, { x: 58, y: 12 }, { x: 75, y: 58 }, { x: 20, y: 65 }
  ].sort(() => Math.random() - 0.5);

  const arena = document.getElementById("t3-arena");
  const btns = [];

  for (let n = 1; n <= 5; n++) {
    const b = document.createElement("button");
    b.className = "win-btn t3-num-btn";
    b.textContent = n;
    const z = zones[n - 1];
    b.style.left = `calc(${z.x}% + ${Math.floor(Math.random() * 6)}%)`;
    b.style.top = `calc(${z.y}% + ${Math.floor(Math.random() * 8)}%)`;
    b.onclick = () => {
      if (nextNum > 5) return;
      if (n === nextNum) {
        AudioSys.playOk();
        b.classList.add("done");
        b.disabled = true;
        nextNum++;
        document.getElementById("task-feedback").innerHTML = "";
        if (nextNum > 5) {
          completeCurrentTask("順番を正しく認識しました。<br>基本的な数字の理解を確認しました。");
        }
      } else {
        AudioSys.playError();
        nextNum = 1;
        btns.forEach(x => { x.classList.remove("done"); x.disabled = false; });
        document.getElementById("task-feedback").innerHTML = `<div class="error-box">順番が違います！1からやり直してください。</div>`;
      }
    };
    arena.appendChild(b);
    btns.push(b);
  }
}

// TASK 4: QUICK SORT
function task4QuickSort() {
  const items = [
    { name: "🍎 りんご", cat: "fruit" },
    { name: "🥕 にんじん", cat: "veg" },
    { name: "🍌 バナナ", cat: "fruit" },
    { name: "🥔 じゃがいも", cat: "veg" },
    { name: "🍇 ぶどう", cat: "fruit" },
    { name: "🥬 キャベツ", cat: "veg" }
  ];
  let idx = 0;

  renderTaskWrapper({
    num: 4,
    name: "QUICK SORT",
    desc: "表示されたものを正しい分類に分けてください。",
    opHtml: `
      <div style="text-align:center;">
        <div style="font-size:12px; color:#555;">残り <b id="t4-rem">6</b> 個</div>
        <div id="t4-item" style="font-size:26px; font-weight:bold; background:#fff; border:2px solid #000080; padding:16px; margin:12px auto; max-width:240px;"></div>
        <div style="display:flex; justify-content:center; gap:14px;">
          <button class="win-btn primary" id="t4-fruit" style="min-width:110px; min-height:42px; font-size:15px;">🍎 果物</button>
          <button class="win-btn primary" id="t4-veg" style="min-width:110px; min-height:42px; font-size:15px;">🥕 野菜</button>
        </div>
      </div>
    `
  });

  const showItem = () => {
    document.getElementById("t4-rem").textContent = items.length - idx;
    document.getElementById("t4-item").textContent = items[idx].name;
  };

  const pick = (cat) => {
    if (idx >= items.length) return;
    if (items[idx].cat === cat) {
      AudioSys.playOk();
      idx++;
      document.getElementById("task-feedback").innerHTML = "";
      if (idx >= items.length) {
        document.getElementById("t4-rem").textContent = "0";
        document.getElementById("t4-item").textContent = "分類完了！";
        document.getElementById("t4-fruit").disabled = true;
        document.getElementById("t4-veg").disabled = true;
        completeCurrentTask("分類完了。<br>農業分野への適性も確認されました。");
      } else {
        showItem();
      }
    } else {
      AudioSys.playError();
      document.getElementById("task-feedback").innerHTML = `<div class="error-box">違います！${items[idx].name} はそちらの分類ではありません。</div>`;
    }
  };

  document.getElementById("t4-fruit").onclick = () => pick("fruit");
  document.getElementById("t4-veg").onclick = () => pick("veg");
  showItem();
}

// TASK 5: FIND THE DIFFERENCE
function task5FindDiff() {
  const found = new Set();

  renderTaskWrapper({
    num: 5,
    name: "FIND THE DIFFERENCE",
    desc: "2つの画像の違いを3つ見つけてタップしてください。（発見：<span id='t5-cnt'>0</span> / 3）",
    opHtml: `
      <div class="t5-boards">
        <div class="t5-svg-wrap">
          <div style="font-size:11px; font-weight:bold;">画像 A</div>
          <svg id="t5-svg-a" viewBox="0 0 180 160"></svg>
        </div>
        <div class="t5-svg-wrap">
          <div style="font-size:11px; font-weight:bold;">画像 B</div>
          <svg id="t5-svg-b" viewBox="0 0 180 160"></svg>
        </div>
      </div>
    `
  });

  const buildSvg = (isB) => `
    <rect x="4" y="4" width="172" height="152" fill="#f7fbff" stroke="#000080" stroke-width="2"/>
    <polygon points="90,22 72,54 108,54" fill="#ff9933" stroke="#000" stroke-width="2"/>
    <rect x="24" y="75" width="132" height="6" fill="#008080"/>

    <!-- 違い1：右上の星 -->
    ${!isB ? `<polygon points="145,16 149,26 160,26 151,33 154,43 145,37 136,43 139,33 130,26 141,26" fill="#ffd43b" stroke="#000" stroke-width="1.5"/>` : ""}
    <circle cx="145" cy="30" r="24" fill="transparent" data-diff="1" style="cursor:pointer;"/>

    <!-- 違い2：左下の丸の色 -->
    <circle cx="44" cy="122" r="18" fill="${isB ? "#1e66ff" : "#ff3b30"}" stroke="#000" stroke-width="2" data-diff="2"/>
    <circle cx="44" cy="122" r="26" fill="transparent" data-diff="2" style="cursor:pointer;"/>

    <!-- 違い3：右下の四角の数 -->
    <rect x="108" y="108" width="22" height="22" fill="#2ecc71" stroke="#000" stroke-width="2" data-diff="3"/>
    ${isB ? `<rect x="136" y="108" width="22" height="22" fill="#2ecc71" stroke="#000" stroke-width="2" data-diff="3"/>` : ""}
    <circle cx="134" cy="119" r="28" fill="transparent" data-diff="3" style="cursor:pointer;"/>

    <g id="${isB ? "t5-marks-b" : "t5-marks-a"}"></g>
  `;

  const svgA = document.getElementById("t5-svg-a");
  const svgB = document.getElementById("t5-svg-b");
  svgA.innerHTML = buildSvg(false);
  svgB.innerHTML = buildSvg(true);

  const coords = {
    "1": { x: 145, y: 30 },
    "2": { x: 44, y: 122 },
    "3": { x: 134, y: 119 }
  };

  const handleSvgClick = (e) => {
    if (found.size >= 3) return;
    const d = e.target.getAttribute("data-diff");
    if (!d) {
      AudioSys.playClick();
      document.getElementById("task-feedback").innerHTML = `<div class="reply-box">そこは同じようです。他の場所を探してみてください！</div>`;
      return;
    }
    if (found.has(d)) return;

    AudioSys.playOk();
    found.add(d);
    const c = coords[d];
    ["t5-marks-a", "t5-marks-b"].forEach(gid => {
      const g = document.getElementById(gid);
      const circle = document.createElementNS("http://www.w3.org/2000/svg", "circle");
      circle.setAttribute("cx", c.x);
      circle.setAttribute("cy", c.y);
      circle.setAttribute("r", "24");
      circle.setAttribute("fill", "none");
      circle.setAttribute("stroke", "#ff0000");
      circle.setAttribute("stroke-width", "4");
      g.appendChild(circle);
    });
    document.getElementById("t5-cnt").textContent = found.size;
    document.getElementById("task-feedback").innerHTML = "";

    if (found.size === 3) {
      completeCurrentTask("3つの違いを発見しました。<br>観察能力を確認しました。");
    }
  };

  svgA.onclick = handleSvgClick;
  svgB.onclick = handleSvgClick;
}

// TASK 6: MEMORY TEST + 妹の誕生日質問
function task6MemoryTest() {
  const pool = [
    { id: "apple", icon: "🍎", name: "りんご" },
    { id: "star",  icon: "⭐", name: "星" },
    { id: "cat",   icon: "🐱", name: "猫" },
    { id: "car",   icon: "🚗", name: "車" },
    { id: "cake",  icon: "🍰", name: "ケーキ" },
    { id: "dog",   icon: "🐶", name: "犬" },
    { id: "clock", icon: "⏰", name: "時計" },
    { id: "music", icon: "🎵", name: "音符" }
  ];
  const targets = pool.slice(0, 4);
  const targetIds = new Set(targets.map(x => x.id));
  const picked = new Set();

  const renderMemorizePhase = (secLeft = 3) => {
    clearStageTimers();
    renderTaskWrapper({
      num: 6,
      name: "MEMORY TEST",
      desc: "短い情報を覚えてください。",
      opHtml: `
        <div style="text-align:center;">
          <div style="font-weight:bold; color:#000080;" id="t6-timer">あと ${secLeft} 秒で隠れます...</div>
          <div class="t6-show-grid">
            ${targets.map(x => `<div class="t6-card"><div>${x.icon}</div><span>${x.name}</span></div>`).join("")}
          </div>
        </div>
      `
    });

    let rem = secLeft;
    const iv = regStageTimer(setInterval(() => {
      rem--;
      const el = document.getElementById("t6-timer");
      if (rem > 0) {
        if (el) el.textContent = `あと ${rem} 秒で隠れます...`;
      } else {
        clearInterval(iv);
        renderRecallPhase();
      }
    }, 1000));
  };

  const renderRecallPhase = () => {
    picked.clear();
    renderTaskWrapper({
      num: 6,
      name: "MEMORY TEST",
      desc: "さっき表示されていた4つのアイコンをすべて選んでください。",
      opHtml: `
        <div class="t6-choices" id="t6-choices"></div>
        <div style="display:flex; justify-content:center; gap:10px; margin-top:8px;">
          <button class="win-btn primary" id="t6-check">回答する</button>
          <button class="win-btn" id="t6-hint">💡 もう一度見る（ヒント）</button>
        </div>
      `
    });

    const cWrap = document.getElementById("t6-choices");
    const shuffled = [...pool].sort(() => Math.random() - 0.5);
    shuffled.forEach(item => {
      const btn = document.createElement("button");
      btn.className = "t6-choice-btn";
      btn.innerHTML = `<div>${item.icon}</div><span>${item.name}</span>`;
      btn.onclick = () => {
        AudioSys.playClick();
        if (picked.has(item.id)) {
          picked.delete(item.id);
          btn.classList.remove("picked");
        } else {
          picked.add(item.id);
          btn.classList.add("picked");
        }
      };
      cWrap.appendChild(btn);
    });

    document.getElementById("t6-hint").onclick = () => {
      AudioSys.playClick();
      renderMemorizePhase(2);
    };

    document.getElementById("t6-check").onclick = () => {
      const ok = picked.size === targetIds.size && [...picked].every(id => targetIds.has(id));
      if (ok) {
        renderBirthdayFollowup();
      } else {
        AudioSys.playError();
        document.getElementById("task-feedback").innerHTML = `<div class="error-box">違います！「もう一度見る」を使うか、4つ選び直してください。</div>`;
      }
    };
  };

  const renderBirthdayFollowup = () => {
    AudioSys.playOk();
    renderTaskWrapper({
      num: 6,
      name: "MEMORY TEST",
      desc: "記憶力を確認しました。ただし、明日には忘れている可能性があります。",
      opHtml: `
        <div style="padding:6px;">
          <div style="font-weight:bold; margin-bottom:6px;">▼ 追加質問</div>
          <p style="font-size:15px; font-weight:bold; margin-top:4px;">「妹の誕生日はいつですか？」</p>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px; margin-top:10px;">
            <button class="win-btn t6-bday" data-b="12/8">12月8日</button>
            <button class="win-btn t6-bday" data-b="12/10">12月10日</button>
            <button class="win-btn t6-bday" data-b="12/25">12月25日</button>
            <button class="win-btn t6-bday" data-b="unknown">知らない</button>
          </div>
        </div>
      `
    });

    document.querySelectorAll(".t6-bday").forEach(btn => {
      btn.onclick = () => {
        const val = btn.dataset.b;
        if (val === "12/10") {
          document.querySelectorAll(".t6-bday").forEach(b => b.disabled = true);
          completeCurrentTask("妹の誕生日を覚えているとは、なかなかやるのう。");
        } else {
          AudioSys.playError();
          document.getElementById("task-feedback").innerHTML = `<div class="error-box">残念。妹の誕生日は12月10日です。（「12月10日」を選び直してください）</div>`;
        }
      };
    });
  };

  renderMemorizePhase(3);
}

// TASK 7: FINAL TASK
function task7FinalTask() {
  renderTaskWrapper({
    num: 7,
    name: "FINAL TASK",
    desc: "画面に表示されたボタンをすべて押してください。",
    opHtml: `<div class="t7-arena" id="t7-arena"></div>`
  });

  const arena = document.getElementById("t7-arena");
  const posList = [
    { x: 8, y: 12 }, { x: 64, y: 14 }, { x: 35, y: 40 }, { x: 12, y: 68 }, { x: 68, y: 68 }
  ];
  let pressed = 0;
  let lastDodges = 0;

  posList.forEach((p, idx) => {
    const btn = document.createElement("button");
    btn.className = "win-btn primary t7-btn";
    btn.textContent = `ボタン${idx + 1}`;
    btn.style.left = p.x + "%";
    btn.style.top = p.y + "%";

    const tryDodge = (e) => {
      if (btn.disabled) return;
      if (pressed === 4 && lastDodges < 2) {
        if (e && e.type === "touchstart") e.preventDefault();
        lastDodges++;
        AudioSys.playClick();
        const maxX = Math.max(10, arena.clientWidth - btn.offsetWidth - 10);
        const maxY = Math.max(10, arena.clientHeight - btn.offsetHeight - 10);
        btn.style.left = Math.floor(Math.random() * maxX) + "px";
        btn.style.top = Math.floor(Math.random() * maxY) + "px";
        document.getElementById("task-feedback").innerHTML = `<div class="reply-box">最後のボタンが逃げてます！（あと少しで捕まります）</div>`;
        return true;
      }
      return false;
    };

    btn.addEventListener("mouseenter", () => tryDodge(null));
    btn.addEventListener("touchstart", (e) => {
      if (pressed === 4 && lastDodges < 2) tryDodge(e);
    }, { passive: false });

    btn.onclick = () => {
      if (btn.disabled) return;
      if (tryDodge(null)) return;
      AudioSys.playOk();
      btn.disabled = true;
      btn.textContent = "済 ✓";
      pressed++;
      document.getElementById("task-feedback").innerHTML = "";
      if (pressed === 5) {
        completeCurrentTask(
          "全業務が完了しました。<br>お疲れ様でした。<br>なお、給料は発生しません。",
          "最終試験へ進む >>"
        );
      }
    };

    arena.appendChild(btn);
  });
}

// ==========================================
// 27ツナ 2回目 (画面端トースト)
// ==========================================
function triggerSecondTunaToast() {
  if (state.tunaShownSecond) return;
  state.tunaShownSecond = true;
  const toast = document.getElementById("tuna-toast");
  toast.textContent = "🐟 27ツナ";
  toast.style.display = "block";
  AudioSys.playClick();

  setTimeout(() => {
    if (toast.style.display === "block") {
      toast.innerHTML = "🐟 27ツナ<br><span style='font-weight:normal;'>さっきのダジャレ、覚えていますか？</span>";
    }
  }, 1400);

  setTimeout(() => {
    hideTunaToast();
  }, 5500);
}

function hideTunaToast() {
  document.getElementById("tuna-toast").style.display = "none";
}

// ==========================================
// STAGE 7: FINAL EXAM
// ==========================================
function renderStage7FinalExam() {
  setMainTitle("FINAL EXAMINATION");
  state.s7Step = 1;
  state.s7BtnDodges = 0;
  drawStage7Step();
  regStageTimer(setTimeout(triggerSecondTunaToast, 1800));
}

function drawStage7Step() {
  const body = document.getElementById("win-main-body");
  if (state.s7Step === 1) {
    body.innerHTML = `
      <div class="stage-banner">STAGE 7 : FINAL EXAMINATION</div>
      <div class="sys-msg">最終試験を開始します。</div>
      <div style="font-weight:bold; margin-bottom:6px;">試験 1 / 3：合格ボタン</div>
      <p>下の「合格」ボタンをクリックしてください。</p>
      <div class="runaway-area" id="s7-area">
        <button class="win-btn primary" id="s7-pass-btn">合格</button>
      </div>
      <div id="s7-msg1" style="margin-top:8px;"></div>
    `;
    const area = document.getElementById("s7-area");
    const btn = document.getElementById("s7-pass-btn");
    const msg = document.getElementById("s7-msg1");

    const dodge = (e) => {
      if (state.s7BtnDodges >= 5) return;
      if (e && e.type === "touchstart") e.preventDefault();
      state.s7BtnDodges++;
      AudioSys.playClick();
      btn.classList.add("runaway-btn-abs");
      const maxX = Math.max(10, area.clientWidth - btn.offsetWidth - 10);
      const maxY = Math.max(10, area.clientHeight - btn.offsetHeight - 10);
      btn.style.left = Math.floor(Math.random() * maxX) + "px";
      btn.style.top = Math.floor(Math.random() * maxY) + "px";
      msg.innerHTML = state.s7BtnDodges < 5
        ? `<div class="reply-box">合格ボタンが逃げています！（あと ${5 - state.s7BtnDodges} 回追いかけてください）</div>`
        : `<div class="reply-box">ボタンが疲れました。今なら押せます！</div>`;
    };

    btn.addEventListener("mouseenter", dodge);
    btn.addEventListener("touchstart", dodge, { passive: false });
    btn.onclick = () => {
      if (state.s7BtnDodges < 3) { dodge({ type: "click" }); return; }
      AudioSys.playOk();
      btn.disabled = true;
      msg.innerHTML = `<div class="reply-box">合格です。おめでとうございます。</div>
        <div style="text-align:right; margin-top:10px;"><button class="win-btn primary" onclick="state.s7Step=2; drawStage7Step();">次の試験へ &gt;&gt;</button></div>`;
    };
  } else if (state.s7Step === 2) {
    body.innerHTML = `
      <div class="stage-banner">STAGE 7 : FINAL EXAMINATION</div>
      <div style="font-weight:bold; margin-bottom:6px;">試験 2 / 3：重要な選択</div>
      <p style="font-size:15px; font-weight:bold;">「あなたにとって最も重要なものは何ですか？」</p>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px; margin-top:12px;">
        <button class="win-btn s7-q2-opt">家族</button>
        <button class="win-btn s7-q2-opt">お金</button>
        <button class="win-btn s7-q2-opt">睡眠</button>
        <button class="win-btn s7-q2-opt">妹</button>
      </div>
      <div id="s7-q2-res"></div>
    `;
    document.querySelectorAll(".s7-q2-opt").forEach(b => {
      b.onclick = () => {
        AudioSys.playOk();
        document.querySelectorAll(".s7-q2-opt").forEach(x => x.disabled = true);
        document.getElementById("s7-q2-res").innerHTML = `
          <div class="reply-box" style="margin-top:12px;">
            ほうほう。<br>
          </div>
          <div style="text-align:right; margin-top:10px;">
            <button class="win-btn primary" onclick="state.s7Step=3; drawStage7Step();">最終契約へ &gt;&gt;</button>
          </div>`;
      };
    });
  } else if (state.s7Step === 3) {
    body.innerHTML = `
      <div class="stage-banner">STAGE 7 : FINAL EXAMINATION</div>
      <div style="font-weight:bold; margin-bottom:6px;">試験 3 / 3：無期限契約</div>
      <p style="font-size:15px; font-weight:bold;">「妹を一生大切にしますか？」</p>
      <div style="display:flex; gap:12px; margin-top:12px;">
        <button class="win-btn primary" id="s7-c-yes">はい</button>
        <button class="win-btn" id="s7-c-no">いいえ</button>
      </div>
      <div id="s7-c-res"></div>
    `;
    document.getElementById("s7-c-no").onclick = () => {
      AudioSys.playError();
      document.getElementById("s7-c-res").innerHTML = `
        <div class="error-box">この選択肢は現在利用できません。</div>`;
    };
    document.getElementById("s7-c-yes").onclick = () => {
      AudioSys.playOk();
      document.getElementById("s7-c-yes").disabled = true;
      document.getElementById("s7-c-no").disabled = true;
      document.getElementById("s7-c-res").innerHTML = `
        <div class="sys-msg" style="margin-top:14px; background:#e8ffe8; border-color:#008000;">
          <b>契約が成立しました。</b><br><br>
          契約期間：無期限<br>
          解約：不可<br>
          違約金：妹の機嫌
        </div>
        <div style="text-align:right;">
          <button class="win-btn primary" onclick="goToStage(8)">次へ進む &gt;&gt;</button>
        </div>`;
    };
  }
}

// ==========================================
// STAGE 8: ADMINISTRATOR ACCESS (CMD) - パスワードのみ「げんけいきん」
// ==========================================
function renderStage8AdminAccess() {
  setMainTitle("ADMINISTRATOR ACCESS");
  state.s8Fails = 0;
  const body = document.getElementById("win-main-body");
  body.innerHTML = `
    <div class="cmd-screen">
      <div>Microsoft(R) Sister Windows 98</div>
      <div>(C)Copyright SisterCorp 1998-2026.</div>
      <br>
      <div>C:\\SISTER_SYSTEM&gt; login</div>
      <div style="color:#ffff00; margin:6px 0;">管理者パスワードを入力してください。</div>
      <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap; margin-top:8px;">
        <span>PASSWORD:</span>
        <input class="cmd-input" id="s8-pass" placeholder="ここに入力" autocomplete="off">
        <button class="win-btn" id="s8-login-btn">実行</button>
      </div>
      <div id="s8-log" style="margin-top:12px; white-space:pre-wrap;"></div>
    </div>
  `;

  const passInput = document.getElementById("s8-pass");
  passInput.focus();

  const submit = () => {
    const val = passInput.value.trim();
    const log = document.getElementById("s8-log");
    if (val === "げんけいきん" || val === "妹") {
      AudioSys.playOk();
      passInput.disabled = true;
      document.getElementById("s8-login-btn").disabled = true;
      runAdminSequence(log);
    } else {
      AudioSys.playError();
      state.s8Fails++;
      let hintText = `アクセス拒否\nヒント：このシステムを作った人の名前です（ひらがな）。`;
      if (state.s8Fails >= 3) {
        hintText += `\n\n[システム特別救済] 答えは「げんけいきん」または「妹」です！`;
      }
      log.innerHTML = `<span style="color:#ff5555;">${escapeHtml(hintText)}</span>`;
      if (state.s8Fails >= 3) {
        const autoBtn = document.createElement("button");
        autoBtn.className = "win-btn";
        autoBtn.style.marginTop = "8px";
        autoBtn.textContent = "「げんけいきん」を自動入力して実行";
        autoBtn.onclick = () => {
          passInput.value = "げんけいきん";
          submit();
        };
        log.appendChild(document.createElement("br"));
        log.appendChild(autoBtn);
      }
    }
  };

  document.getElementById("s8-login-btn").onclick = submit;
  passInput.onkeydown = (e) => { if (e.key === "Enter") submit(); };
}

function runAdminSequence(logEl) {
  logEl.innerHTML = `<span style="color:#00ff66;">ACCESS GRANTED\n\n管理者：妹\nユーザー：姉\nアクセスレベル：最高権限\n\n「このシステムは妹によって管理されています。」</span>\n\n`;

  const steps = [
    { t: 1000, text: "System shutting down...\n", color: "#cccccc" },
    { t: 1800, text: "Deleting sister...\n", color: "#cccccc" },
    { t: 2600, text: "Deleting sister...\n", color: "#cccccc" },
    { t: 3400, text: "ERROR!\nSister cannot be deleted.\n\n", color: "#ff5555" },
    { t: 4000, text: "「妹の削除に失敗しました。」\n「理由：重要なシステムファイルです。」", color: "#ffff00" }
  ];

  steps.forEach(s => {
    regStageTimer(setTimeout(() => {
      if (s.color === "#ff5555") AudioSys.playError();
      else AudioSys.playClick();
      const span = document.createElement("span");
      span.style.color = s.color;
      span.textContent = s.text;
      logEl.appendChild(span);
    }, s.t));
  });

  regStageTimer(setTimeout(() => {
    const wrap = document.createElement("div");
    wrap.style.marginTop = "16px";
    wrap.innerHTML = `<button class="win-btn primary" id="s8-complete-btn">認証を完了してデスクトップへ &gt;&gt;</button>`;
    logEl.appendChild(wrap);
    document.getElementById("s8-complete-btn").onclick = () => {
      AudioSys.playStartup();
      goToStage(9);
    };
  }, 4500));
}

// ==========================================
// STAGE 9 & FINAL STAGE: AUTHENTICATED DESKTOP
// ==========================================
function renderAuthenticatedDesktop() {
  state.authenticated = true;
  setMainTitle("SISTER SYSTEM 98 (認証完了)");
  document.getElementById("win-main-body").innerHTML = `
    <div style="text-align:center; padding:18px 10px;">
      <div style="font-size:36px; margin-bottom:10px;">✅</div>
      <div style="font-weight:bold; font-size:16px; color:#006600; margin-bottom:10px;">本人確認が正式に完了しました</div>
      <p style="font-size:13px; line-height:1.7;">
        デスクトップに作成された「重要.txt」と「プレゼント.txt」を開いてください。<br>
        （※「ごみ箱」の中身も更新されています）
      </p>
      <div style="margin-top:16px; display:flex; justify-content:center; gap:10px; flex-wrap:wrap;">
        #<button class="win-btn primary" onclick="openImportantTxt()">📝 「重要.txt」を開く</button>
        #<button class="win-btn primary" onclick="openGiftTxt()">🎁 「プレゼント.txt」を開く</button>
      </div>
    </div>
  `;
  closeWin("win-main");
  document.getElementById("important-icon").style.display = "flex";
  document.getElementById("start-important-item").style.display = "flex";
  document.getElementById("gift-icon").style.display = "flex";
  document.getElementById("start-gift-item").style.display = "flex";
  AudioSys.startBgm("gentle");

  if (state.windows["win-bin"].open) {
    renderRecycleBinContents();
  }

  showModal({
    title: "認証完了",
    icon: "🎉",
    message: "システム認証が正式に完了しました！\n\nデスクトップに「重要.txt」と「プレゼント.txt」が作成されました。\nクリックして開いてみてください。\n\n（※認証完了に伴い、「ごみ箱」の中身も更新されたようです…？）",
    buttons: [
      { label: "デスクトップを見る", primary: false, onClick: null }
    ]
  });
}

// ==========================================
// DESKTOP APPS & HIDDEN EVENTS
// ==========================================
function openSystemInfo() {
  AudioSys.playClick();
  document.getElementById("win-sysinfo-body").innerHTML = `
    <div style="font-weight:bold; color:#000080; border-bottom:1px solid #808080; padding-bottom:4px; margin-bottom:10px;">
      SISTER SYSTEM INFORMATION
    </div>
    <table style="width:100%; font-size:13px; border-collapse:collapse;">
      <tr><td style="padding:4px 0; font-weight:bold;">開発者：</td><td>妹：慧欣</td></tr>
      <tr><td style="padding:4px 0; font-weight:bold;">管理者：</td><td>妹：慧欣</td></tr>
      <tr><td style="padding:4px 0; font-weight:bold;">最高権限：</td><td>妹：慧欣</td></tr>
      <tr><td style="padding:4px 0; font-weight:bold;">ユーザー権限：</td><td>姉：慧娟</td></tr>
      <tr><td style="padding:4px 0; font-weight:bold;">変更可能な設定：</td><td>なし</td></tr>
    </table>
    <div style="text-align:right; margin-top:12px;">
      <button class="win-btn primary" onclick="closeWin('win-sysinfo')">OK</button>
    </div>
  `;
  openWin("win-sysinfo");
}

function openMyComputer() {
  AudioSys.playClick();
  state.windows["win-explorer"].title = "マイコンピュータ";
  document.getElementById("explorer-title").textContent = "マイコンピュータ";
  document.getElementById("explorer-desc").textContent = "システム内のドライブ一覧（妹が管理しています）";
  const list = document.getElementById("explorer-list");
  list.innerHTML = "";
  const drives = [
    { icon: "💾", name: "3.5インチ FD (A:)", msg: "フロッピーディスクは入っていません。（1998年の遺産）" },
    { icon: "💿", name: "姉妹の思い出 (C:)", msg: "空き容量：無限大（思い出はプライスレス）" },
    { icon: "🔒", name: "妹の権限 (D:)", msg: "アクセス拒否：お姉ちゃんには閲覧権限がありません。" }
  ];
  drives.forEach(d => {
    const el = document.createElement("div");
    el.className = "file-item";
    el.innerHTML = `<div style="font-size:28px;">${d.icon}</div><div style="margin-top:4px;">${d.name}</div>`;
    el.onclick = () => {
      AudioSys.playClick();
      showModal({ title: d.name, icon: d.icon, message: d.msg });
    };
    list.appendChild(el);
  });
  openWin("win-explorer");
}

function openMyDocuments() {
  AudioSys.playClick();
  state.windows["win-explorer"].title = "マイドキュメント";
  document.getElementById("explorer-title").textContent = "マイドキュメント";
  document.getElementById("explorer-desc").textContent = "保存されているドキュメント一覧";
  const list = document.getElementById("explorer-list");
  list.innerHTML = "";
  const docs = [
    { icon: "📄", name: "取扱説明書.txt", fn: () => openNotepad({ title: "取扱説明書.txt", text: "姉妹認証システム 98 取扱説明書\n\n1. 妹の言うことには逆らわないでください。\n2. 妹の誕生日は12月10日です。\n3. 27歳は「2(ツ)7(ナ)」です。" }) },
    { icon: "🚫", name: "妹の悪口.txt", fn: openWaruguchiFile }
  ];
  docs.forEach(d => {
    const el = document.createElement("div");
    el.className = "file-item";
    el.innerHTML = `<div style="font-size:28px;">${d.icon}</div><div style="margin-top:4px;">${d.name}</div>`;
    el.onclick = () => { AudioSys.playClick(); d.fn(); };
    list.appendChild(el);
  });
  openWin("win-explorer");
}

function openRecycleBin() {
  AudioSys.playClick();
  renderRecycleBinContents();
  openWin("win-bin");
}

function renderRecycleBinContents() {
  const desc = document.getElementById("bin-desc");
  const list = document.getElementById("bin-file-list");
  desc.textContent = state.authenticated
    ? "ごみ箱内のファイル一覧（認証完了後：秘密ファイルが解放されました）"
    : "ごみ箱内のファイル一覧";

  const files = [
    { name: "姉妹喧嘩履歴.txt", icon: "📄", onClick: openKenkaFile },
    { name: "重要なファイル.txt", icon: "📄", onClick: openDummyImportantFile },
    { name: "妹の悪口.txt", icon: "🚫", onClick: openWaruguchiFile }
  ];

  if (state.authenticated) {
    files.push({ name: "妹の黒歴史.txt", icon: "🔒", special: true, onClick: confirmKurorekishi });
  }

  list.innerHTML = "";
  files.forEach(f => {
    const item = document.createElement("div");
    item.className = "file-item";
    item.innerHTML = `
      <div style="font-size:28px;">${f.icon}</div>
      <div style="margin-top:4px; word-break:break-all; ${f.special ? "color:#aa0000; font-weight:bold;" : ""}">${escapeHtml(f.name)}</div>
    `;
    item.onclick = () => {
      AudioSys.playClick();
      f.onClick();
    };
    list.appendChild(item);
  });
}

function openNotepad({ title, text, typewriter = false, extraHtml = "", extraButtons = [], onFinish = null }) {
  clearTypewriter();
  state.windows["win-notepad"].title = title + " - メモ帳";
  document.getElementById("notepad-title").textContent = title + " - メモ帳";

  const sheetEl = document.getElementById("notepad-sheet");
  const contentEl = document.getElementById("notepad-content");
  const extraEl = document.getElementById("notepad-extra-html");
  const actionsEl = document.getElementById("notepad-actions");
  contentEl.textContent = "";
  extraEl.innerHTML = extraHtml || "";
  actionsEl.innerHTML = "";
  sheetEl.scrollTop = 0;

  openWin("win-notepad");

  let done = !typewriter;

  const finishDisplay = () => {
    if (done) return;
    done = true;
    clearTypewriter();
    contentEl.textContent = text;
    if (onFinish) onFinish();
    const skipBtn = document.getElementById("np-skip-btn");
    if (skipBtn) skipBtn.style.display = "none";
  };

  if (typewriter) {
    let idx = 0;
    const step = () => {
      if (done) return;
      if (idx < text.length) {
        const ch = text[idx];
        contentEl.textContent += ch;
        sheetEl.scrollTop = sheetEl.scrollHeight;
        idx++;
        const delay = (ch === "\n" || ch === "。" || ch === "、") ? 100 : 36;
        typewriterTimer = setTimeout(step, delay);
      } else {
        done = true;
        if (onFinish) onFinish();
        const skipBtn = document.getElementById("np-skip-btn");
        if (skipBtn) skipBtn.style.display = "none";
      }
    };
    contentEl.onclick = finishDisplay;
    step();

    const skipBtn = document.createElement("button");
    skipBtn.id = "np-skip-btn";
    skipBtn.className = "win-btn";
    skipBtn.textContent = "全文表示";
    skipBtn.onclick = () => { AudioSys.playClick(); finishDisplay(); };
    actionsEl.appendChild(skipBtn);
  } else {
    contentEl.textContent = text;
    contentEl.onclick = null;
  }

  const rightWrap = document.createElement("div");
  rightWrap.style.display = "flex";
  rightWrap.style.gap = "8px";
  rightWrap.style.flexWrap = "wrap";
  rightWrap.style.marginLeft = "auto";

  extraButtons.forEach(eb => {
    const b = document.createElement("button");
    b.className = "win-btn" + (eb.primary ? " primary" : "");
    b.textContent = eb.label;
    b.onclick = () => { AudioSys.playClick(); eb.onClick(); };
    rightWrap.appendChild(b);
  });

  const closeBtn = document.createElement("button");
  closeBtn.className = "win-btn";
  closeBtn.textContent = "ファイルを閉じる";
  closeBtn.onclick = closeNotepad;
  rightWrap.appendChild(closeBtn);

  actionsEl.appendChild(rightWrap);
}

function closeNotepad() {
  clearTypewriter();
  closeWin("win-notepad");
}

function openKenkaFile() {
  openNotepad({
    title: "姉妹喧嘩履歴.txt",
    text: "姉妹喧嘩履歴\n----------------\n記録件数：0件\n最終更新：永遠に未更新\n備考：非常に平和な姉妹です。"
  });
}

function openDummyImportantFile() {
  openNotepad({
    title: "重要なファイル.txt",
    text: "【極秘重要事項】\n\n1. お姉ちゃんは優しい。\n2. 妹の誕生日も忘れないこと（12月10日）。\n3. マグロは27歳（ツナ）。"
  });
}

function openWaruguchiFile() {
  AudioSys.playError();
  showModal({
    title: "妹の悪口.txt",
    icon: "🚫",
    message: "このファイルは存在しません。\n妹の悪口を記録することは禁止されています。"
  });
}

function confirmKurorekishi() {
  if (!state.authenticated) return;
  AudioSys.playError();
  showModal({
    title: "CONFIDENTIAL FILE",
    icon: "⚠️",
    message: "警告：このファイルには妹の秘密が含まれています。\n本当に開きますか？",
    buttons: [
      { label: "はい", primary: true, onClick: openKurorekishi },
      { label: "いいえ", primary: false, onClick: null }
    ]
  });
}

function openKurorekishi() {
  const secretText =
`妹の黒歴史

あなたの妹は巷で「メンヘラ製造機」と噂されています。

……。

詳しい内容については、ここでは割愛します。

時間があって、聞いてあげてもいいよって気が向いたら、
また話を聞いてあげてください。

そして彼女は最近、好きな食べ物を自覚しました。


アメリカンドックです。

以前はカルパスが好物でしたが、
今はアメリカンドックが大好きです。

どれくらい好きだったかというと、１ヶ月分のお小遣い(2000円)を
すべてカルパスに費やしたことがあります。

高校のクラスで「カルパスパーティーだ！」と言って、
１人でその大量のカルパスを爆食いしていました。

当時15歳。

多くのクラスメイトは苦笑していたそうです。

担任には逆に気に入られました。

ദ്ദി ｡＞⥿＜｡ )✧

※このファイルの閲覧履歴は記録されません。
※妹本人には秘密です。`;

  openNotepad({
    title: "妹の黒歴史.txt",
    text: secretText,
    typewriter: true,
    extraButtons: [
      {
        label: "削除を試みる",
        onClick: () => {
          AudioSys.playError();
          showModal({
            title: "削除エラー",
            icon: "🔒",
            message: "削除権限がありません。\n黒歴史はシステムのコアに永久保存されています。"
          });
        }
      }
    ]
  });
}

function openImportantTxt() {
  AudioSys.playOk();
  AudioSys.startBgm("gentle");
  state.importantOpened = true;

  const birthdayMsg =
`「システム認証が完了しました。」
「開発者からメッセージが届いています。」
「彼女は姉を喜ばせたかったが、金欠過ぎるゆえ、」
「今はこのお祝い方法しか思いつかなかったそうです。」

「1999年12月8日生まれ。
今年で27歳になりました。」


お姉ちゃん、誕生日おめでとう！

今まで一緒に旅行に行ったり、最近だとバイオハザードのイベントに行ったり、いろんな楽しい時間を過ごせて嬉しいです。いつも連れてってくれてありがとう！

これからも健康に気をつけて、お仕事頑張ってね。
また一緒にいろんなところに遊びに行きましょー！

これからもよろしくね～

PS：忙しいのにプレイしてくれて感謝です(*- -)(*_ _)
　　クオリティは高くないですが、愛は込めましたよ（笑）

From：慧欣`;

  openNotepad({
    title: "重要.txt",
    text: birthdayMsg,
    typewriter: true,
    extraButtons: [
      {
        label: "🎁 プレゼント.txtを開く",
        primary: true,
        onClick: openGiftTxt
      },
      {
        label: "シャットダウン",
        primary: false,
        onClick: askFinalShutdown
      }
    ]
  });
}

function copyGiftCode() {
  AudioSys.playClick();
  const feedbackEl = document.getElementById("gift-copy-status");
  const showDone = () => {
    AudioSys.playOk();
    if (feedbackEl) {
      feedbackEl.textContent = "✓ コピーしました！下のリンク先で貼り付けてください。";
    }
  };

  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(AMAZON_GIFT_CODE).then(showDone).catch(() => fallbackCopy(showDone));
  } else {
    fallbackCopy(showDone);
  }
}

function fallbackCopy(onSuccess) {
  const ta = document.createElement("textarea");
  ta.value = AMAZON_GIFT_CODE;
  ta.style.position = "fixed";
  ta.style.left = "-9999px";
  document.body.appendChild(ta);
  ta.select();
  try {
    document.execCommand("copy");
    onSuccess();
  } catch (e) {
    const feedbackEl = document.getElementById("gift-copy-status");
    if (feedbackEl) feedbackEl.textContent = "番号を長押し・選択してコピーしてください。";
  }
  document.body.removeChild(ta);
}

function openGiftTxt() {
  if (!state.authenticated) return;
  AudioSys.playOk();
  AudioSys.startBgm("gentle");
  state.giftOpened = true;

  const giftText =
`気持ちばかりのプレゼントです。

好きなものでも買ってください！
2000円ですけど（笑）`;

  const giftHtml = `
    <div class="gift-card-box">
      <div style="font-weight:bold; font-size:13px; color:#994400;">
        🎁 Amazonギフトカード番号
      </div>
      <div class="gift-code-row">
        <span class="gift-code-text" id="gift-code-display">${escapeHtml(AMAZON_GIFT_CODE)}</span>
        <button class="win-btn" type="button" onclick="copyGiftCode()">📋 番号をコピー</button>
      </div>
      <div id="gift-copy-status" style="font-size:12px; color:#006600; min-height:18px; margin-bottom:8px;"></div>

      <div style="font-weight:bold; font-size:13px; margin-bottom:4px;">
        ▼ Amazonギフトカード登録サイト（番号入力ページ）
        <a class="win-btn primary" href="${escapeHtml(AMAZON_REDEEM_URL)}" target="_blank" rel="noopener noreferrer" onclick="AudioSys.playOk()">
          🌐 Amazonでギフトカードを登録する
        </a>
      </div>
      <div style="font-size:11px; color:#555555; margin-top:8px;">
        ※クリックすると別タブでAmazonのギフトカード登録画面が開きます。
      </div>
    </div>
  `;

  openNotepad({
    title: "プレゼント.txt",
    text: giftText,
    typewriter: false,
    extraHtml: giftHtml,
    extraButtons: [
      {
        label: "シャットダウン",
        primary: true,
        onClick: askFinalShutdown
      }
    ]
  });
}

function startMenuShutdown() {
  if (!state.authenticated) {
    AudioSys.playError();
    showModal({
      title: "終了エラー",
      icon: "🛑",
      message: "終了権限がありません。\nまずは「SISTER SYSTEM 98」をクリアしてください。"
    });
  } else {
    askFinalShutdown();
  }
}

function askFinalShutdown() {
  AudioSys.playClick();
  showModal({
    title: "シャットダウン",
    icon: "🔌",
    message: "本当に終了しますか？",
    buttons: [
      { label: "はい", primary: true, onClick: executeFinalShutdown },
      {
        label: "いいえ",
        primary: false,
        onClick: () => {
          showModal({
            title: "SISTER SYSTEM 98",
            icon: "😊",
            message: "まだ遊びたいんですね。\n仕方ありません。もう少し遊んでいってください。"
          });
        }
      }
    ]
  });
}

function executeFinalShutdown() {
  AudioSys.stopBgm();
  AudioSys.playStartup();
  document.getElementById("end-screen").style.display = "flex";
}

function restartAllGame() {
  AudioSys.playClick();
  clearSeqTimers();
  clearStageTimers();
  clearTypewriter();
  AudioSys.stopBgm();

  document.getElementById("end-screen").style.display = "none";
  document.getElementById("bsod-overlay").classList.remove("active");
  document.getElementById("desktop").style.display = "none";
  document.getElementById("login-screen").style.display = "none";
  document.getElementById("loading-screen").style.display = "none";
  document.getElementById("bios-screen").style.display = "none";
  document.getElementById("power-screen").style.display = "none";
  document.getElementById("important-icon").style.display = "none";
  document.getElementById("start-important-item").style.display = "none";
  document.getElementById("gift-icon").style.display = "none";
  document.getElementById("start-gift-item").style.display = "none";
  document.getElementById("sister-start-badge").style.display = "inline-block";
  document.getElementById("win-main-body").innerHTML = "";

  state.stage = 2;
  state.mainOpenedOnce = false;
  state.authenticated = false;
  state.importantOpened = false;
  state.giftOpened = false;
  state.tunaShownSecond = false;
  Object.keys(state.windows).forEach(id => {
    state.windows[id].open = false;
    state.windows[id].minimized = false;
    document.getElementById(id).classList.add("hidden");
    delete document.getElementById(id).dataset.positioned;
  });
  renderTaskbar();
  runNoticeSequence();
}

// 起動開始（注意書き画面から）
runNoticeSequence();
</script>
</body>
</html>
"""

components.html(GAME_HTML, height=800, scrolling=False)
