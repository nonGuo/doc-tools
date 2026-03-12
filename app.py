"""
文档处理工具合集 - Flask 后端
Document Processing Tools Collection
"""

from flask import Flask, jsonify, request, send_file
from typing import Dict
import os
import tempfile
from app.xmind_generator import generate_xmind, XMindGenerator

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
    支持生成：PDF, DOCX, XLSX, XMind 等格式
    """
    data = request.get_json()
    if not data:
        return jsonify({'error': '请提供 JSON 数据'}), 400
    
    doc_type = data.get('type', 'xmind')
    
    if doc_type == 'xmind':
        return generate_xmind_document(data)
    
    return jsonify({
        'message': '生成功能开发中',
        'type': doc_type,
        'data': data
    })


def generate_xmind_document(data: Dict) -> tuple:
    """
    生成 XMind 思维导图
    
    入参结构:
    {
        "type": "xmind",
        "output": "filename.xmind",  // 可选，不提供则返回临时文件
        "content": {
            "title": "中心主题",
            "note": "备注说明",      // 可选
            "style": {               // 可选，预留扩展
                "fillColor": "#FFD700"
            },
            "children": [
                {
                    "title": "子主题 1",
                    "note": "...",   // 可选
                    "style": {...},  // 可选
                    "children": [...]
                }
            ]
        }
    }
    """
    content = data.get('content')
    if not content:
        return jsonify({'error': '缺少 content 字段'}), 400
    
    if 'title' not in content:
        return jsonify({'error': 'content 必须包含 title 字段'}), 400
    
    try:
        output_path = data.get('output')
        
        if output_path:
            # 确保在 uploads 目录
            output_path = os.path.join('uploads', os.path.basename(output_path))
            os.makedirs('uploads', exist_ok=True)
        
        filepath = generate_xmind(content, output_path)
        
        # 如果指定了输出路径，返回文件下载
        if output_path:
            return send_file(filepath, as_attachment=True, 
                           download_name=os.path.basename(filepath))
        else:
            # 临时文件，返回路径信息
            return jsonify({
                'message': 'XMind 生成成功',
                'filepath': filepath,
                'tip': '临时文件，请及时下载'
            })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/generate/xmind', methods=['POST'])
def generate_xmind_direct():
    """
    XMind 生成快捷接口
    直接传入树状结构，无需包装
    """
    tree = request.get_json()
    if not tree or 'title' not in tree:
        return jsonify({'error': '请提供包含 title 的树状结构'}), 400
    
    try:
        filepath = generate_xmind(tree)
        return jsonify({
            'message': 'XMind 生成成功',
            'filepath': filepath
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
