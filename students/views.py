
# Create your views here.
import json,random,threading,time,serial
from django.http import HttpResponse,JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from . models import Student #额外加这句话
def index(request):
    return HttpResponse("这里调用了第一个函数")

def insert(request):
    s = Student(student_id='00005',
                    name='小汪',
                    password='123456',
                    sex='男',
                    school='计算机学院',
                    major='计算机科学与技术',
                    age=18)
    s.save()   #个人不推荐这种用法
    return HttpResponse("插入成功")

def insert_data(request):
    s = Student.objects.create(student_id='00006',
                                    name='喵喵',
                                    password='123456',
                                    sex='女',
                                    school='前言交叉学院',
                                    major='人工智能',
                                    age=20)
    return HttpResponse("插入成功")

def query(request):
    data=Student.objects.filter(age=30).values()  #查询所有女同学数据
    return HttpResponse(data)

def query_get(request):
    data=Student.objects.filter(age=30).get()
    return HttpResponse(data.name)

def count(request):
    cnt=Student.objects.filter(sex='男').count()
    return HttpResponse(cnt)

def exist(request):
    if Student.objects.filter(pk=2).exists(): #存在返回真，不存在返回假
        data=Student.objects.filter(pk=2).get()
        return HttpResponse(data.name)
    else:
        return HttpResponse("数据不存在")
    
def update(request):
    Student.objects.filter(pk=1).update(name='王五',age=25)
    return HttpResponse('修改成功')

@csrf_exempt
def test(request):
    if request.method=="POST":
        data=json.loads(request.body)
        username = data.get('username')
        password = data.get('password')
        print("用户名：", username)
        print("密码：", password)
        return HttpResponse("请求成功")
    else:
        return HttpResponse("不是一个有效请求")


def score_line(request):
    data = {
        "names": ["张三", "李四", "王五", "赵六", "小明"],
        "scores": [80, 92, 75, 88, 95]
    }
    return JsonResponse(data)

def dynamic_data(request):
    """
    每次请求返回一个新的数据点
    """

    # 当前时间，作为横坐标
    current_time = time.strftime("%H:%M:%S")

    # 随机生成一个数据，模拟传感器数据、流量数据、温度数据等
    value = random.randint(60, 100)

    data = {
        "time": current_time,
        "value": value
    }

    return JsonResponse(data)


# 全局变量
ser = None
is_serial_open = False
is_receiving = False

current_data = {
    "temperature": 0,
    "humidity": 0,
    "time": ""
}

def get_mock_data(request):
    """
    没有真实硬件时，用这个接口模拟温湿度数据
    """
    data = {
        "temperature": round(random.uniform(20, 35), 1),
        "humidity": round(random.uniform(40, 80), 1),
        "time": time.strftime("%H:%M:%S")
    }

    return JsonResponse({
        "code": 200,
        "data": data
    })

def open_serial(request):
    """
    打开串口
    """
    global ser, is_serial_open

    try:
        # 根据自己电脑修改 COM 口
        ser = serial.Serial(   #固定的
            port="COM1",  #如果有串口
            baudrate=115200,  #和下位机一致
            timeout=1
        )

        is_serial_open = True

        return JsonResponse({
            "code": 200,
            "msg": "串口打开成功"
        })

    except Exception as e:
        return JsonResponse({
            "code": 500,
            "msg": f"串口打开失败：{str(e)}"
        })


def close_serial(request):
    """
    关闭串口
    """
    global ser, is_serial_open, is_receiving

    try:
        is_receiving = False

        if ser and ser.is_open:
            ser.close()

        is_serial_open = False

        return JsonResponse({
            "code": 200,
            "msg": "串口已关闭"
        })

    except Exception as e:
        return JsonResponse({
            "code": 500,
            "msg": f"串口关闭失败：{str(e)}"
        })

#启用了线程
def read_serial_data():
    """
    后台线程：持续读取串口数据
    """
    global ser, is_receiving, current_data

    print("接收线程已启动，is_receiving =", is_receiving)

    while is_receiving:
        try:
            if ser and ser.is_open:
                line = ser.readline().decode("GBK") #编码GBK
                print(line)
                # 假设下位机发送格式为：25.6,60.2/n
                if line:
                    hum = line[0:4]
                    temp = line[5:10]
                    current_data = {
                        "temperature": float(temp),
                        "humidity": float(hum),
                        "time": time.strftime("%H:%M:%S")
                    }

            time.sleep(1)

        except Exception as e:
            print("读取串口数据错误：", e)

def start_receive(request):
    """
    开始接收数据
    """
    global is_receiving

    if is_receiving:
        return JsonResponse({
            "code": 200,
            "msg": "已经在接收数据"
        })

    is_receiving = True

    t = threading.Thread(target=read_serial_data)   #创建一个线程对象，启动对应的函数
    t.daemon = True                        #设置守护线程，主进程结束后线程也结束
    t.start()                           #启动进程

    return JsonResponse({
        "code": 200,
        "msg": "开始接收数据"
    })


def stop_receive(request):
    """
    停止接收数据
    """
    global is_receiving

    is_receiving = False

    return JsonResponse({
        "code": 200,
        "msg": "已停止接收数据"
    })


def get_sensor_data(request):
    """
    前端定时获取最新温湿度数据
    """
    return JsonResponse({
        "code": 200,
        "data": current_data
    })