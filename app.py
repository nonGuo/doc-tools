"""
文档处理工具合集 - Flask 后端
Document Processing Tools Collection
"""

from flask import Flask, jsonify, request
import os

app = Flask(__name__)

# 配置
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# 确保上传目录存在
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


@app.route('/')
def index():
    """API 首页"""
    return jsonify({
        'name': '文档处理工具合集',
        'version': '0.1.0',
        'endpoints': {
            'parse': '/api/parse',
            'generate': '/api/generate',
            'health': '/api/health'
        }
    })


@app.route('/api/health')
def health():
    """健康检查"""
    return jsonify({'status': 'ok'})


@app.route('/api/parse', methods=['POST'])
def parse_document():
    """
    文档解析接口
    支持：PDF, DOCX, XLSX, TXT 等格式
    """
    if 'file' not in request.files:
        return jsonify({'error': '请上传文件'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': '文件名为空'}), 400
    
    # TODO: 实现文档解析逻辑
    return jsonify({
        'message': '解析功能开发中',
        'filename': file.filename
    })


@app.route('/api/generate', methods=['POST'])
def generate_document():
    """
    文档生成接口
    支持生成：PDF, DOCX, XLSX 等格式
    """
    data = request.get_json()
    if not data:
        return jsonify({'error': '请提供 JSON 数据'}), 400
    
    # TODO: 实现文档生成逻辑
    return jsonify({
        'message': '生成功能开发中',
        'data': data
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
