# 习题

本页按第二章到第七章分节出题，每节的题目大致由易到难。建议先自己写代码求解，并用代回、数值计算等方法检验，再对照后半部分的参考解答。同一道题往往有多种解法，参考解答只给出其中一种。

## 题目

### 第二章 SymPy 初步

**习题 2-1** 创建符号$$x$$和$$y$$，写出表达式$$\dfrac{x^2+2xy}{(x-y)^3}$$，并求它在$$x=3,y=1$$时的值。

**习题 2-2** 用分数形式精确计算$$\dfrac12+\dfrac13+\dfrac17$$，再求它的小数近似值。

**习题 2-3** 用 `==` 比较$$(x-y)(x^2+xy+y^2)$$与$$x^3-y^3$$，结果是什么？它们在数学上是否相等？

**习题 2-4** 用 `Eq` 写出方程$$x^2-5x+6=0$$，求出它的解，并把解代回方程检验。

**习题 2-5** 分别计算 `8 ** (1/3)` 和 `Integer(8) ** Rational(1, 3)`，说明两者的区别。

**习题 2-6** 直接化简$$\ln(e^x)$$，SymPy 不会得到$$x$$。原因是什么？怎样创建符号$$x$$才能得到$$x$$？

### 第三章 SymPy 基础

**习题 3-1** 化简$$\sin^4x-\cos^4x$$。

**习题 3-2** 展开$$(x+y+1)^3$$，并求展开式中$$xy$$项的系数。

**习题 3-3** 在有理数范围内分解因式$$x^4+4$$。

**习题 3-4** 分别在复数范围和实数范围内解方程$$x^3=1$$。

**习题 3-5** 解方程组$$\begin{cases} x+y=5 \\ xy=6 \end{cases}$$。

**习题 3-6** 解不等式$$x^2-x-6>0$$和$$|2x-1|<3$$。

**习题 3-7** 在同一坐标系中画出$$y=e^{-x/5}\sin 3x$$和它的两条包络线$$y=\pm e^{-x/5}$$，$$0\le x\le 10$$。

### 第四章 微积分

**习题 4-1** 求极限$$\displaystyle\lim_{x\to 0}\frac{\tan x-\sin x}{x^3}$$。

**习题 4-2** 求函数$$y=x^x$$（$$x>0$$）的导数和最小值。

**习题 4-3** 求不定积分$$\displaystyle\int x\arctan x\,\mathrm dx$$，并计算反常积分$$\displaystyle\int_0^{+\infty}x^2e^{-x}\,\mathrm dx$$。

**习题 4-4** 求解初值问题$$y''-3y'+2y=e^{3x}$$，$$y(0)=0$$，$$y'(0)=0$$。

**习题 4-5** 把$$\ln(1+x)$$展开成$$x$$的幂级数，写到$$x^5$$项；再求级数$$\displaystyle\sum_{n=1}^{\infty}\frac{n}{2^n}$$的和。

**习题 4-6** 求过三点$$(1,0,0)$$、$$(0,2,0)$$、$$(0,0,3)$$的平面方程，以及原点到该平面的距离。

**习题 4-7** 求函数$$f(x,y)=x^3+y^3-3xy$$的极值。

**习题 4-8** 计算二重积分$$\displaystyle\iint_D xy\,\mathrm d\sigma$$，其中$$D$$是由$$y=x$$和$$y=x^2$$围成的区域。

### 第五章 线性代数

**习题 5-1** 计算行列式

$$
\begin{vmatrix}
a & b & b & b \\
b & a & b & b \\
b & b & a & b \\
b & b & b & a
\end{vmatrix}
$$

并把结果分解因式。

**习题 5-2** 设$$A=\begin{pmatrix} 0 & 3 & 3 \\ 1 & 1 & 0 \\ -1 & 2 & 3 \end{pmatrix}$$，且$$AX=A+2X$$，求矩阵$$X$$。

**习题 5-3** $$t$$取何值时，向量组$$(1,1,1)^{\mathrm T}$$、$$(1,2,3)^{\mathrm T}$$、$$(1,3,t)^{\mathrm T}$$线性相关？此时把第三个向量用前两个表示出来。

**习题 5-4** 讨论$$\lambda$$取何值时，方程组

$$
\begin{cases}
\lambda x_1+x_2+x_3=1 \\
x_1+\lambda x_2+x_3=\lambda \\
x_1+x_2+\lambda x_3=\lambda^2
\end{cases}
$$

有唯一解、无解、有无穷多解，并在有解时求出解。

**习题 5-5** 斐波那契数列满足$$F_0=0$$，$$F_1=1$$，$$F_{n+2}=F_{n+1}+F_n$$。设$$A=\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$$，则$$A^n=\begin{pmatrix} F_{n+1} & F_n \\ F_n & F_{n-1} \end{pmatrix}$$（$$n\ge 1$$）。通过把$$A$$对角化，求$$F_n$$的通项公式，并计算$$F_{10}$$。

**习题 5-6** 用正交变换把二次型$$f=x_1^2+4x_2^2+4x_3^2-4x_1x_2+4x_1x_3-8x_2x_3$$化为标准形。

**习题 5-7** $$\lambda$$取何值时，二次型$$f=x_1^2+4x_2^2+4x_3^2+2\lambda x_1x_2-2x_1x_3+4x_2x_3$$正定？

### 第六章 概率论与统计学

**习题 6-1** 掷两枚骰子，已知点数之和为 8，求至少有一枚是 3 点的概率。

**习题 6-2** 某种产品的次品率为 0.1，从中独立地抽取 10 件，求至少有 2 件次品的概率。

**习题 6-3** 某种疾病的患病率为 1%。患者检测呈阳性的概率为 99%，健康人检测呈阳性的概率为 5%。某人检测呈阳性，求他确实患病的概率。

**习题 6-4** 随机变量$$X$$的概率密度为$$f(x)=kx(1-x)$$（$$0\le x\le 1$$），其余各处为 0。求常数$$k$$、期望、方差和$$P\{X>0.8\}$$。

**习题 6-5** 某次考试的成绩服从$$N(70,100)$$。求成绩在 60 到 85 分之间的概率，以及成绩排在前 10% 的最低分数。

**习题 6-6** 用三种方法教授同一内容，各抽取 5 名学生测验，成绩如下（示例数据）。假定各组成绩是来自正态总体的独立样本，并且方差相等，在显著性水平 0.05 下检验三种方法的平均成绩有无显著差异。

| 方法 | 成绩 |
|---|---|
| 甲 | 78, 82, 75, 80, 85 |
| 乙 | 88, 85, 91, 84, 87 |
| 丙 | 72, 79, 74, 77, 73 |

**习题 6-7** 一组观测数据如下（示例数据）。假定误差相互独立，服从均值为 0、方差相同的正态分布。求$$y$$对$$x$$的回归直线方程，在显著性水平 0.01 下检验线性关系是否显著，并预测$$x=9$$时的$$y$$。

| $$x$$ | 2 | 4 | 5 | 7 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| $$y$$ | 3.1 | 5.2 | 5.8 | 8.3 | 8.9 | 11.2 | 12.8 |

### 第七章 偏微分方程

**习题 7-1** 判断下列方程的类型：（1）$$u_{xx}+4u_{xy}+3u_{yy}=0$$；（2）$$u_{xx}+2u_{xy}+u_{yy}=0$$；（3）$$u_{xx}+u_{xy}+u_{yy}=0$$。

**习题 7-2** 求方程$$u_x+u_y=u$$的通解，并检验。

**习题 7-3** 求方程$$x\,u_x+y\,u_y=u$$（$$x>0$$）的通解，并检验。

**习题 7-4** 用分离变量法把方程$$u_t=u_{xx}-u$$化为两个常微分方程。

**习题 7-5** 设$$f$$和$$g$$是任意二阶可导的函数，验证$$u=f(x-at)+g(x+at)$$满足波动方程$$u_{tt}=a^2u_{xx}$$。

**习题 7-6** 两端固定的弦的振动满足

$$
\begin{cases}
u_{tt}=u_{xx}, & 0<x<1,\ t>0 \\
u(0,t)=u(1,t)=0 \\
u(x,0)=\sin\pi x+\frac12\sin 3\pi x,\quad u_t(x,0)=0
\end{cases}
$$

求$$u(x,t)$$，并检验方程、边界条件和初始条件。

## 参考解答

下面的代码要按顺序运行，后面的代码会用到前面导入的函数和定义的符号。

### 第二章解答

```python
from sympy import Eq, Integer, N, Rational, exp, log, simplify, solve, symbols

x, y = symbols('x y')
```

**习题 2-1**

```python
expr = (x**2 + 2 * x * y) / (x - y)**3
expr.subs({x: 3, y: 1})
```

```text
15/8
```

手工核对：分子为$$9+6=15$$，分母为$$2^3=8$$。

**习题 2-2**

```python
total = Rational(1, 2) + Rational(1, 3) + Rational(1, 7)
print(total, N(total, 8))
```

```text
41/42 0.97619048
```

**习题 2-3**

```python
left = (x - y) * (x**2 + x * y + y**2)
right = x**3 - y**3
print(left == right)
print(simplify(left - right))
```

```text
False
0
```

`==` 比较的是表达式的结构，两者的写法不同，所以得到 `False`。两式之差化简后为 0，说明它们在数学上相等。

**习题 2-4**

```python
equation = Eq(x**2 - 5 * x + 6, 0)
roots = solve(equation, x)
print(roots)
print([equation.subs(x, root) for root in roots])
```

```text
[2, 3]
[True, True]
```

代回后两个等式都成立，方程的解是 2 和 3。

**习题 2-5**

```python
print(8 ** (1 / 3), type(8 ** (1 / 3)).__name__)
print(Integer(8) ** Rational(1, 3), type(Integer(8) ** Rational(1, 3)).__name__)
```

```text
2.0 float
2 Integer
```

前者是 Python 的浮点运算，指数 `1/3` 已经是近似值，结果是浮点数；后者是 SymPy 的精确运算，结果是整数 2。

**习题 2-6**

```python
r = symbols('r', real=True)
print(simplify(log(exp(x))))
print(log(exp(r)))
```

```text
log(exp(x))
r
```

SymPy 默认符号可以取复数。对复数，$$\ln(e^x)$$与$$x$$可能相差$$2\pi\mathrm i$$的整数倍，例如$$x=2\pi\mathrm i$$时$$\ln(e^x)=0$$，所以不能化简。创建符号时声明 `real=True`，就能得到$$x$$本身。

### 第三章解答

```python
import matplotlib.pyplot as plt
import numpy as np
from sympy import (Abs, S, cos, expand, factor, lambdify, nonlinsolve, sin, solve_univariate_inequality,
                   solveset)
```

**习题 3-1**

```python
simplify(sin(x)**4 - cos(x)**4)
```

```text
-cos(2*x)
```

因为$$\sin^4x-\cos^4x=(\sin^2x+\cos^2x)(\sin^2x-\cos^2x)=-\cos 2x$$，结果正确。

**习题 3-2**

```python
expanded = expand((x + y + 1)**3)
print(expanded)
print(expanded.coeff(x, 1).coeff(y, 1))
```

```text
x**3 + 3*x**2*y + 3*x**2 + 3*x*y**2 + 6*x*y + 3*x + y**3 + 3*y**2 + 3*y + 1
6
```

三个因式中一个取$$x$$、一个取$$y$$、一个取 1，共有$$3!=6$$种取法，所以系数是 6。

**习题 3-3**

```python
result = factor(x**4 + 4)
print(result)
print(expand(result))
```

```text
(x**2 - 2*x + 2)*(x**2 + 2*x + 2)
x**4 + 4
```

**习题 3-4**

```python
print(solveset(x**3 - 1, x))
print(solveset(x**3 - 1, x, domain=S.Reals))
```

```text
{1, -1/2 - sqrt(3)*I/2, -1/2 + sqrt(3)*I/2}
{1}
```

复数范围内有三个根，实数范围内只有 1。

**习题 3-5**

```python
nonlinsolve([x + y - 5, x * y - 6], [x, y])
```

```text
{(2, 3), (3, 2)}
```

$$x$$和$$y$$是方程$$z^2-5z+6=0$$的两个根，即 2 和 3，次序可以交换，所以有两组解。

**习题 3-6**

```python
print(solve_univariate_inequality(r**2 - r - 6 > 0, r, relational=False))
print(solve_univariate_inequality(Abs(2 * r - 1) < 3, r, relational=False))
```

```text
Union(Interval.open(-oo, -2), Interval.open(3, oo))
Interval.open(-1, 2)
```

即$$x<-2$$或$$x>3$$；$$-1<x<2$$。

**习题 3-7**

```python
curve = exp(-x / 5) * sin(3 * x)
envelope = exp(-x / 5)
points = np.linspace(0, 10, 500)
curve_values = lambdify(x, curve, 'numpy')(points)
envelope_values = lambdify(x, envelope, 'numpy')(points)
plt.plot(points, curve_values, label=r'$e^{-x/5}\sin 3x$')
plt.plot(points, envelope_values, 'k--', linewidth=0.8, label=r'$\pm e^{-x/5}$')
plt.plot(points, -envelope_values, 'k--', linewidth=0.8)
plt.xlabel('x')
plt.legend()
plt.show()
```

![衰减振动曲线与它的包络线](../media/generated/C-damped.png)

### 第四章解答

```python
from sympy import (Function, Plane, Point3D, atan, checkodesol, diff, dsolve,
                   hessian, integrate, limit, oo, series, summation, tan)

n = symbols('n', integer=True, positive=True)
p = symbols('p', positive=True)
```

**习题 4-1**

```python
fraction = (tan(x) - sin(x)) / x**3
print(limit(fraction, x, 0))
print(N(fraction.subs(x, Rational(1, 100)), 8))
```

```text
1/2
0.50001250
```

取$$x=0.01$$作数值核对，函数值约为 0.500，与极限$$\frac12$$相符。

**习题 4-2** 用正数符号$$p$$代替$$x$$。

```python
f = p**p
print(diff(f, p))
critical = solve(diff(f, p), p)
print(critical, f.subs(p, critical[0]), N(f.subs(p, critical[0]), 6))
print(simplify(diff(f, p, 2).subs(p, critical[0])) > 0)
```

```text
p**p*(log(p) + 1)
[exp(-1)] exp(-exp(-1)) 0.692201
True
```

导数为$$x^x(\ln x+1)$$，唯一的驻点是$$x=\frac1e$$。导数在$$0<x<\frac1e$$时为负，在$$x>\frac1e$$时为正，所以函数在$$x=\frac1e$$处取得最小值$$e^{-1/e}\approx 0.692$$。最后一行说明二阶导数在该点为正，与这个结论一致。

**习题 4-3**

```python
antiderivative = integrate(x * atan(x), x)
print(antiderivative)
print(simplify(diff(antiderivative, x) - x * atan(x)))
print(integrate(x**2 * exp(-x), (x, 0, oo)))
```

```text
x**2*atan(x)/2 - x/2 + atan(x)/2
0
2
```

不定积分的结果还要加上任意常数$$C$$。第二行对结果求导，与被积函数相减得 0。反常积分的值是$$\Gamma(3)=2!=2$$。

**习题 4-4**

```python
u = Function('u')
ode = Eq(u(x).diff(x, 2) - 3 * u(x).diff(x) + 2 * u(x), exp(3 * x))
solution = dsolve(ode, u(x), ics={u(0): 0, u(x).diff(x).subs(x, 0): 0})
print(expand(solution))
print(checkodesol(ode, solution))
print(solution.rhs.subs(x, 0), solution.rhs.diff(x).subs(x, 0))
```

```text
Eq(u(x), exp(3*x)/2 - exp(2*x) + exp(x)/2)
(True, 0)
0 0
```

解为$$y=\frac12e^x-e^{2x}+\frac12e^{3x}$$。后两行检验了方程和两个初始条件。

**习题 4-5**

```python
print(series(log(1 + x), x, 0, 6))
print(summation(n / 2**n, (n, 1, oo)))
print(sum(k / 2**k for k in range(1, 60)))
```

```text
x - x**2/2 + x**3/3 - x**4/4 + x**5/5 + O(x**6)
2
2.0
```

最后一行是前 59 项的和。它的精确值是$$2-\dfrac{61}{2^{59}}$$，与 2 的差太小，浮点数表示不出来，所以显示为 `2.0`。

**习题 4-6**

```python
z = symbols('z')
corners = [Point3D(1, 0, 0), Point3D(0, 2, 0), Point3D(0, 0, 3)]
plane = Plane(*corners)
print(plane.equation(x, y, z))
print([plane.equation(x, y, z).subs({x: c.x, y: c.y, z: c.z}) for c in corners])
print(plane.distance(Point3D(0, 0, 0)))
```

```text
6*x + 3*y + 2*z - 6
[0, 0, 0]
6/7
```

平面方程为$$6x+3y+2z-6=0$$，也可以由截距式$$\frac x1+\frac y2+\frac z3=1$$直接得到。原点到平面的距离是$$\frac{6}{\sqrt{36+9+4}}=\frac67$$。

**习题 4-7**

```python
a, b = symbols('a b', real=True)
g = a**3 + b**3 - 3 * a * b
stationary = solve([g.diff(a), g.diff(b)], [a, b], dict=True)
H = hessian(g, (a, b))
for point in stationary:
    print(point, g.subs(point), H.subs(point).det(), H.subs(point)[0, 0])
```

```text
{a: 0, b: 0} 0 -9 0
{a: 1, b: 1} -1 27 6
```

这里用$$a,b$$表示$$x,y$$，并声明为实数，以排除复数解。每行依次是驻点、函数值、黑塞矩阵的行列式和$$f_{xx}$$。在$$(0,0)$$处行列式为$$-9<0$$，不是极值点；在$$(1,1)$$处行列式为$$27>0$$且$$f_{xx}=6>0$$，取得极小值$$-1$$。函数没有极大值。

**习题 4-8** 两条曲线交于$$x=0$$和$$x=1$$，在这两点之间$$x^2\le x$$。

```python
print(integrate(x * y, (y, x**2, x), (x, 0, 1)))
print(integrate(x * y, (x, y, y**Rational(1, 2)), (y, 0, 1)))
```

```text
1/24
1/24
```

交换积分次序后结果相同，都是$$\frac1{24}$$。

### 第五章解答

```python
from sympy import GramSchmidt, Matrix, eye, linsolve, reduce_inequalities, sqrt
```

**习题 5-1**

```python
a, b = symbols('a b')
D = Matrix(4, 4, lambda i, j: a if i == j else b)
print(factor(D.det()))
```

```text
(a - b)**3*(a + 3*b)
```

即$$(a+3b)(a-b)^3$$。

**习题 5-2** 移项得$$(A-2E)X=A$$，所以$$X=(A-2E)^{-1}A$$。

```python
A = Matrix([[0, 3, 3], [1, 1, 0], [-1, 2, 3]])
X = (A - 2 * eye(3)).inv() * A
print(X)
print(A * X == A + 2 * X)
```

```text
Matrix([[0, 3, 3], [-1, 2, 3], [1, 1, 0]])
True
```

**习题 5-3** 三个三维向量线性相关，等价于它们组成的行列式为 0。

```python
t = symbols('t')
v1, v2, v3 = Matrix([1, 1, 1]), Matrix([1, 2, 3]), Matrix([1, 3, t])
print(solve(Matrix.hstack(v1, v2, v3).det(), t))
print(linsolve((Matrix.hstack(v1, v2), v3.subs(t, 5)), [a, b]))
```

```text
[5]
{(-1, 2)}
```

$$t=5$$时线性相关，此时第三个向量等于第二个向量的 2 倍减去第一个向量。

**习题 5-4**

```python
k = symbols('lambda')
unknowns = symbols('x1:4')
A = Matrix([[k, 1, 1], [1, k, 1], [1, 1, k]])
c = Matrix([1, k, k**2])
print(factor(A.det()))
print([factor(value) for value in list(linsolve((A, c), unknowns))[0]])
for value in (1, -2):
    A0, c0 = A.subs(k, value), c.subs(k, value)
    print(value, A0.rank(), A0.row_join(c0).rank(), linsolve((A0, c0), unknowns))
```

```text
(lambda - 1)**2*(lambda + 2)
[-(lambda + 1)/(lambda + 2), 1/(lambda + 2), (lambda + 1)**2/(lambda + 2)]
1 1 1 {(-x2 - x3 + 1, x2, x3)}
-2 2 3 EmptySet
```

* $$\lambda\ne 1$$且$$\lambda\ne -2$$时，行列式不为 0，有唯一解，即第二行所列的$$x_1,x_2,x_3$$。
* $$\lambda=1$$时，系数矩阵与增广矩阵的秩都是 1，有无穷多解：$$x_1=1-x_2-x_3$$，$$x_2,x_3$$任意。
* $$\lambda=-2$$时，系数矩阵的秩为 2，增广矩阵的秩为 3，无解，所以得到空集。

**习题 5-5**

```python
A = Matrix([[1, 1], [1, 0]])
P, D = A.diagonalize()
print(D)
Q = P.inv()
coefficients = [simplify(P[0, i] * Q[i, 1]) for i in range(2)]
print(coefficients)
formula = sum(coefficients[i] * D[i, i]**n for i in range(2))
print(simplify(expand(formula.subs(n, 10))), (A**10)[0, 1])
```

```text
Matrix([[1/2 - sqrt(5)/2, 0], [0, 1/2 + sqrt(5)/2]])
[-sqrt(5)/5, sqrt(5)/5]
55 55
```

$$A$$的特征值是$$\lambda_1=\frac{1-\sqrt5}{2}$$和$$\lambda_2=\frac{1+\sqrt5}{2}$$。$$F_n$$是$$A^n=PD^nP^{-1}$$右上角的元素，因此是$$\lambda_1^n$$与$$\lambda_2^n$$的线性组合。第二行求出它们的系数是$$-\frac{1}{\sqrt5}$$和$$\frac{1}{\sqrt5}$$，所以

$$
F_n=\frac{1}{\sqrt5}\left[\left(\frac{1+\sqrt5}{2}\right)^n-\left(\frac{1-\sqrt5}{2}\right)^n\right]
$$

第三行用公式和矩阵乘方分别求得$$F_{10}=55$$，两者相同。

**习题 5-6**

```python
x1, x2, x3 = unknowns
f = x1**2 + 4 * x2**2 + 4 * x3**2 - 4 * x1 * x2 + 4 * x1 * x3 - 8 * x2 * x3
A = hessian(f, unknowns) / 2
vectors = [v for _, _, group in A.eigenvects() for v in group]
Q = Matrix.hstack(*GramSchmidt(vectors, True))
print(A.eigenvals())
print(Q)
print(simplify(Q.T * Q), simplify(Q.T * A * Q))
```

```text
{9: 1, 0: 2}
Matrix([[2*sqrt(5)/5, -2*sqrt(5)/15, 1/3], [sqrt(5)/5, 4*sqrt(5)/15, -2/3], [0, sqrt(5)/3, 2/3]])
Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) Matrix([[0, 0, 0], [0, 0, 0], [0, 0, 9]])
```

$$Q$$是正交矩阵。作正交变换$$x=Qy$$，得标准形$$f=9y_3^2$$。这与配方的结果一致：$$f=(x_1-2x_2+2x_3)^2$$。

**习题 5-7**

```python
k = symbols('lambda', real=True)
f = x1**2 + 4 * x2**2 + 4 * x3**2 + 2 * k * x1 * x2 - 2 * x1 * x3 + 4 * x2 * x3
A = hessian(f, unknowns) / 2
minors = [factor(A[:i, :i].det()) for i in (1, 2, 3)]
print(minors)
print(reduce_inequalities([minor > 0 for minor in minors], k))
```

```text
[1, -(lambda - 2)*(lambda + 2), -4*(lambda - 1)*(lambda + 2)]
(-2 < lambda) & (lambda < 1)
```

三个顺序主子式同时大于 0，得$$-2<\lambda<1$$。

### 第六章解答

```python
from scipy import stats
from sympy.stats import Binomial, Die, Normal, P, quantile
```

**习题 6-1**

```python
X, Y = Die('X', 6), Die('Y', 6)
print(P(Eq(X, 3) | Eq(Y, 3), Eq(X + Y, 8)))
```

```text
2/5
```

和为 8 的结果有$$(2,6),(3,5),(4,4),(5,3),(6,2)$$五种，其中两种含有 3 点，所以概率是$$\frac25$$。

**习题 6-2**

```python
X = Binomial('X', 10, Rational(1, 10))
print(N(P(X >= 2), 6))
print(round(1 - 0.9**10 - 10 * 0.1 * 0.9**9, 6))
```

```text
0.263901
0.263901
```

第二行用$$1-P\{X=0\}-P\{X=1\}$$核对。

**习题 6-3** 用贝叶斯公式计算。

```python
prior = Rational(1, 100)
true_positive, false_positive = Rational(99, 100), Rational(5, 100)
print(prior * true_positive / (prior * true_positive + (1 - prior) * false_positive))
```

```text
1/6
```

概率只有$$\frac16$$。原因是患病率很低，健康人的人数多得多，其中误检为阳性的人数超过了真正的患者。

**习题 6-4**

```python
q = symbols('q')
pdf = q * x * (1 - x)
value = solve(integrate(pdf, (x, 0, 1)) - 1, q)[0]
pdf = pdf.subs(q, value)
mean = integrate(x * pdf, (x, 0, 1))
variation = integrate((x - mean)**2 * pdf, (x, 0, 1))
print(value, mean, variation, integrate(pdf, (x, Rational(4, 5), 1)))
```

```text
6 1/2 1/20 13/125
```

由概率密度在$$[0,1]$$上的积分等于 1，得$$k=6$$。期望为$$\frac12$$，与概率密度关于$$x=\frac12$$对称相符；方差为$$\frac1{20}$$，$$P\{X>0.8\}=\frac{13}{125}=0.104$$。

**习题 6-5** 方差是 100，所以标准差是 10。

```python
X = Normal('X', 70, 10)
print(N(P((X > 60) & (X < 85)), 6))
print(N(quantile(X)(Rational(9, 10)), 6))  # quantile 求分位数，是 cdf 的反函数
print(stats.norm.cdf(85, 70, 10) - stats.norm.cdf(60, 70, 10), stats.norm.ppf(0.9, 70, 10))
```

```text
0.774538
82.8155
0.7745375447996848 82.815515655446
```

成绩在 60 到 85 分之间的概率约为 0.7745，前 10% 的最低分数约为 82.8 分。最后一行用 SciPy 核对了两个结果。

**习题 6-6**

```python
groups = [np.array([78, 82, 75, 80, 85]), np.array([88, 85, 91, 84, 87]), np.array([72, 79, 74, 77, 73])]
data = np.concatenate(groups)
between = sum(g.size * (g.mean() - data.mean())**2 for g in groups)
within = sum(((g - g.mean())**2).sum() for g in groups)
F = (between / 2) / (within / 12)
print([float(g.mean()) for g in groups], f'F = {F:.4f}, 临界值 = {stats.f.ppf(0.95, 2, 12):.2f}')
result = stats.f_oneway(*groups)
print(f'F = {result.statistic:.4f}, p = {result.pvalue:.5f}')
```

```text
[80.0, 87.0, 75.0] F = 17.8689, 临界值 = 3.89
F = 17.8689, p = 0.00025
```

$$F$$超过临界值，p 值小于 0.05，所以拒绝「三种方法的平均成绩全部相等」的假设，认为至少有一种方法的平均成绩与其他方法不同。

**习题 6-7**

```python
xs = np.array([2, 4, 5, 7, 8, 10, 12])
ys = np.array([3.1, 5.2, 5.8, 8.3, 8.9, 11.2, 12.8])
fit = stats.linregress(xs, ys)
print(f'斜率 {fit.slope:.4f}, 截距 {fit.intercept:.4f}, p = {fit.pvalue:.2e}')
print(np.polyfit(xs, ys, 1).round(4))
print(f'预测值 {fit.intercept + fit.slope * 9:.2f}')
```

```text
斜率 0.9841, 截距 1.1518, p = 2.25e-07
[0.9841 1.1518]
预测值 10.01
```

p 值远小于 0.01，所以拒绝斜率为 0 的假设，认为$$y$$与$$x$$之间的线性关系显著。

### 第七章解答

```python
from sympy import pi
from sympy.solvers.pde import checkpdesol, pde_separate_mul, pdsolve

f, g, T, W = symbols('f g T W', cls=Function)
t = symbols('t')
w = u(x, y)
```

**习题 7-1**

```python
for A, B, C in ((1, 4, 3), (1, 2, 1), (1, 1, 1)):
    print(B**2 - 4 * A * C)
```

```text
4
0
-3
```

判别式依次大于 0、等于 0、小于 0，所以三个方程依次是双曲型、抛物型、椭圆型。

**习题 7-2**

```python
pde = Eq(w.diff(x) + w.diff(y), w)
solution = pdsolve(pde)
print(solution)
print(checkpdesol(pde, solution))
```

```text
Eq(u(x, y), F(x - y)*exp(x/2 + y/2))
(True, 0)
```

通解中的$$F$$是任意一元可导函数。在$$F(s)$$中取出因子$$e^{-s/2}$$，通解也可以写成$$u=e^xG(x-y)$$的形式。

**习题 7-3**

```python
pde = Eq(x * w.diff(x) + y * w.diff(y), w)
solution = pdsolve(pde)
print(solution)
print(checkpdesol(pde, solution))
```

```text
Eq(u(x, y), x*F(y/x))
(True, 0)
```

通解是$$u=xF\left(\dfrac yx\right)$$，其中$$F$$是任意一元可导函数。

**习题 7-4** 设$$u=W(x)T(t)$$。

```python
pde = Eq(u(x, t).diff(t), u(x, t).diff(x, 2) - u(x, t))
left, right = pde_separate_mul(pde, u(x, t), [W(x), T(t)])
print(left)
print(right)
```

```text
-1 + Derivative(W(x), (x, 2))/W(x)
Derivative(T(t), t)/T(t)
```

两边分别只含$$x$$和$$t$$，所以都等于同一个常数。把它记作$$-\lambda$$，得到两个常微分方程

$$
W''+(\lambda-1)W=0,\qquad T'+\lambda T=0
$$

**习题 7-5** 用$$p$$表示题中的常数$$a$$。

```python
wave = f(x - p * t) + g(x + p * t)
simplify((wave.diff(t, 2) - p**2 * wave.diff(x, 2)).doit())
```

```text
0
```

结果为 0，说明方程成立。

**习题 7-6** 分离变量后，满足边界条件和$$u_t(x,0)=0$$的特解是$$\sin n\pi x\cos n\pi t$$。初始位移恰好是$$n=1$$和$$n=3$$两项的组合，所以

$$
u(x,t)=\sin\pi x\cos\pi t+\frac12\sin 3\pi x\cos 3\pi t
$$

```python
string = sin(pi * x) * cos(pi * t) + sin(3 * pi * x) * cos(3 * pi * t) / 2
print(simplify(string.diff(t, 2) - string.diff(x, 2)))
print(string.subs(x, 0), string.subs(x, 1))
print(string.subs(t, 0), string.diff(t).subs(t, 0))
```

```text
0
0 0
sin(pi*x) + sin(3*pi*x)/2 0
```

三行依次检验方程、边界条件和初始条件，全部满足。
