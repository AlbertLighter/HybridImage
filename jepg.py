from PIL import Image
import os

def resize_image(input_path, output_path, target_width, target_height, 
                quality=80, background_color=(255, 255, 255)):
    """
    缩放图片到指定大小
    
    参数:
    input_path (str): 输入图片路径
    output_path (str): 输出图片路径
    target_width (int): 目标宽度
    target_height (int): 目标高度
    quality (int): JPEG输出质量 (1-100)，默认80
    background_color (tuple): 背景颜色，RGB格式，默认白色
    
    返回:
    PIL.Image: 缩放后的图片对象
    
    异常:
    FileNotFoundError: 输入图片文件不存在
    ValueError: 无效的缩放模式
    """
    
    try:
        # 打开原图片
        with Image.open(input_path) as original_img:
            # 获取原图片尺寸
            original_width, original_height = original_img.size
            print(f"原图片尺寸: {original_width} x {original_height}")
            print(f"目标尺寸: {target_width} x {target_height}")
            
            # 转换为RGB模式（确保兼容性）
            if original_img.mode in ('RGBA', 'LA'):
                # 处理透明图片
                background = Image.new('RGB', original_img.size, background_color)
                if original_img.mode == 'RGBA':
                    background.paste(original_img, mask=original_img.split()[-1])
                else:
                    background.paste(original_img, mask=original_img.split()[-1])
                original_img = background
            elif original_img.mode != 'RGB':
                original_img = original_img.convert('RGB')
            
            resized_img = original_img.resize((target_width, target_height), Image.Resampling.LANCZOS)

            # 保存图片
            if output_path.lower().endswith(('.jpg', '.jpeg')):
                resized_img.save(output_path, 'JPEG', quality=quality, optimize=True)
            else:
                resized_img.save(output_path, quality=quality, optimize=True)
            
            print(f"图片已缩放并保存为: {output_path}")
            print(f"最终尺寸: {resized_img.size[0]} x {resized_img.size[1]}")
            
            return resized_img
            
    except FileNotFoundError:
        raise FileNotFoundError(f"找不到输入图片文件: {input_path}")
    except Exception as e:
        print(f"处理图片时发生错误: {e}")
        return None

if __name__ == '__main__':
    # 创建输入和输出目录
    if not os.path.exists('ii'):
        os.makedirs('ii')
    if not os.path.exists('oi'):
        os.makedirs('oi')

    print("请将需要调整大小的图片放入 'ii' 文件夹中。")
    
    # 示例：调整 'ii' 文件夹中所有图片的尺寸
    # 你可以根据需要修改 target_width 和 target_height
    target_width = 1024
    target_height = 1024
    
    input_dir = 'ii'
    output_dir = 'oi'
    
    # 遍历输入目录中的所有文件
    for filename in os.listdir(input_dir):
        input_path = os.path.join(input_dir, filename)
        output_path = os.path.join(output_dir, filename)
        
        # 检查是否是文件
        if os.path.isfile(input_path):
            try:
                print(f"\n正在处理: {filename}")
                resize_image(input_path, output_path, target_width, target_height)
            except Exception as e:
                print(f"处理 {filename} 时出错: {e}")

    print("\n所有图片处理完毕。")
