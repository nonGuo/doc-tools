"""
文档处理工具合集 - Flask 后端
Document Processing Tools Collection
"""

from flask import Flask, jsonify, request, send_file
from typing import Dict
import os
import tempfile
import json
from app.xmind_generator import generate_xmind, XMindGenerator
from app.xmind_parser import parse_xmind, parse_xmind_to_json, XMindParser
from app.docx_parser import parse_docx, parse_docx_to_file, DocxParser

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
    支持：PDF, DOCX, XLSX, TXT, XMind 等格式
    """
    if 'file' not in request.files:
        return jsonify({'error': '请上传文件'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': '文件名为空'}), 400
    
    # 根据文件类型选择解析器
    filename = file.filename.lower()
    
    if filename.endswith('.xmind'):
        return parse_xmind_file(file)
    
    if filename.endswith('.docx'):
        return parse_docx_file(file)
    
    return jsonify({
        'message': '不支持的文件格式',
        'filename': file.filename,
        'supported': ['xmind', 'docx']
    })


def parse_xmind_file(file) -> tuple:
    """
    解析 XMind 文件
    
    返回格式与生成入参一致：
    {
        "title": "中心主题",
        "note": "...",
        "style": {...},
        "children": [...]
    }
    """
    try:
        # 保存到临时文件
        import tempfile
        temp_path = tempfile.mktemp(suffix='.xmind')
        file.save(temp_path)
        
        # 解析
        tree = parse_xmind(temp_path)
        
        # 清理临时文件
        os.remove(temp_path)
        
        return jsonify({
            'message': '解析成功',
            'filename': file.filename,
            'data': tree
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


def parse_docx_file(file) -> tuple:
    """
    解析 DOCX 文件并返回 Markdown
    
    Args:
        file: Flask request 中的文件对象
        
    Returns:
        JSON 响应
    """
    try:
        # 保存到临时文件
        import tempfile
        temp_path = tempfile.mktemp(suffix='.docx')
        file.save(temp_path)
        
        # 解析为 Markdown
        markdown_content = parse_docx(temp_path)
        
        # 清理临时文件
        os.remove(temp_path)
        
        return jsonify({
            'message': '解析成功',
            'filename': file.filename,
            'format': 'markdown',
            'content': markdown_content
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/parse/xmind', methods=['POST'])
def parse_xmind_direct():
    """
    XMind 解析快捷接口
    上传 XMind 文件，返回标准树状结构 JSON
    """
    if 'file' not in request.files:
        return jsonify({'error': '请上传 XMind 文件'}), 400
    
    file = request.files['file']
    if not file.filename.lower().endswith('.xmind'):
        return jsonify({'error': '请上传 .xmind 格式文件'}), 400
    
    try:
        import tempfile
        temp_path = tempfile.mktemp(suffix='.xmind')
        file.save(temp_path)
        
        # 返回 JSON 字符串
        json_str = parse_xmind_to_json(temp_path)
        
        os.remove(temp_path)
        
        return jsonify({
            'message': '解析成功',
            'filename': file.filename,
            'data': json.loads(json_str)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/parse/docx', methods=['POST'])
def parse_docx_direct():
    """
    DOCX 解析快捷接口
    上传 DOCX 文件，返回 Markdown 格式
    """
    if 'file' not in request.files:
        return jsonify({'error': '请上传 DOCX 文件'}), 400
    
    file = request.files['file']
    if not file.filename.lower().endswith('.docx'):
        return jsonify({'error': '请上传 .docx 格式文件'}), 400
    
    try:
        import tempfile
        temp_path = tempfile.mktemp(suffix='.docx')
        file.save(temp_path)
        
        # 解析为 Markdown
        markdown_content = parse_docx(temp_path)
        
        os.remove(temp_path)
        
        return jsonify({
            'message': '解析成功',
            'filename': file.filename,
            'format': 'markdown',
            'content': markdown_content
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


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
