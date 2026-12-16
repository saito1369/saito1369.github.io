+++
title = "Julia Essentials のまとめ"
date = 2017-03-18
lastmod = 2018-02-21
categories = ["julia", "perl", "python", "r", "ruby"]
draft = false
url = "/blog/2017-03-18-0103_Julia_Essentials.html"
archives = ["2017/03"]
+++

<https://lectures.quantecon.org/jl/julia_essentials.html>
をもとにして, julia 言語での書き方を見てみたのでその記録.
混乱は忘却の素ともいうので, 自分がちょっとだけ知ってる他の言語での書き方との違いを比較しながらみていこうと思う.

<!--more-->


## Common Data Types {#common-data-types}

まずは基本的な型についてみていく.
Julia は他の script 言語とひかくして型の取扱いがちょっとめんどくさい印象.


### 真偽値 {#真偽値}

true, false は言語によって微妙に取扱いがことなる.
0 を true/false どちらに入れるかとか?
各言語でどーなってるのか比較.

<!--list-separator-->

-  julia

    typeof: Bool
    値:   true, false

    julia では Boolian 値は true, false (全部小文字)
    0, 1 は自動で Bool に直してくれない(java と同じ).
    いちいち convert(型, 値) としないといけないようです.

    <http://docs.julialang.org/en/release-0.4/manual/conversion-and-promotion/>
    julia のこの型指定, これからも色々と出て来るみたいだけどちょっと面倒なかんじ.

    ```julia
    # true, false が予約語(小文字で書く)
    x=true
    println(x)

    # 型は Bool 型
    println(typeof(x))

    # こんな感じでかける.
    y= 1 > 2
    println(y)

    @printf("T+F = %d\n",true + false)
    # 数値に直すと true は 1, false は 0
    @printf("sum=%d\n",sum([true,false,false,true]))

    #if(1) とかやると  error となる. 以下の様に書く必要がある.
    if(convert(Bool,1))
        println("1 is true")
    end

    #if(0) とか書くとこれも error となる
    if(convert(Bool,0))
        println("pass")
    else
        println("0 is false")
    end
    ```

    ```text
    true
    Bool
    false
    T+F = 1
    sum=2
    1 is true
    0 is false
    ```

<!--list-separator-->

-  perl

    perl には, true, false に相当する語句がない?
    0, '0', undef, '', (), ('') は false
    それ以外は                     true

    ```perl { linenos=true, linenostart=1 }
    use strict;
    use warnings;
    # 参照:
    # http://stackoverflow.com/questions/1036347/how-do-i-use-boolean-variables-in-perl
    print "true\n"  if(1);
    print "false\n" unless(0);
    ```

    ```text
    true
    false
    ```

<!--list-separator-->

-  python

    python は, True, False(一文字目が大文字)
    1 は True. 0 は False

    ```python { linenos=true, linenostart=1 }
    if(True):
        print("True")

    if(False):
        pass
    else:
        print("False")

    if(1):
        print("1 is True")

    if(0):
        pass
    else:
        print("0 is False")
    ```

    ```text
    True
    False
    1 is True
    0 is False
    ```

<!--list-separator-->

-  R

    R は TRUE, FALSE (全部大文字)
    1 は TRUE, 0 は FALSE

    ```R { linenos=true, linenostart=1 }
    if(TRUE) {
        print("TRUE")
    }
    if(FALSE) {
        print("pass")
    } else {
        print("FALSE")
    }
    if(1) {
        print("1 is TRUE")
    }
    if(0) {
        print("pass")
    }else {
        print("0 is FALSE")
    }
    ```

    ```text
    [1] "TRUE"
    [1] "FALSE"
    [1] "1 is TRUE"
    [1] "0 is FALSE"
    ```

<!--list-separator-->

-  Ruby

    Ruby は true/TRUE どっちでもいいのか?
    他の言語と違い 0 は true!! (何かやな感じ)
    false と nil 以外は true として扱われる.

    ```ruby { linenos=true, linenostart=1 }
    if(TRUE)
        puts("TRUE")
    end

    if(true)
        puts("true")
    end

    if(false)
    else
        puts("false")
    end

    puts("FALSE")        unless(FALSE)
    puts("nil is FALSE") unless(nil)

    if(0)
       puts("0 is true!!")
    end
    ```

    ```text
    TRUE
    true
    false
    FALSE
    nil is FALSE
    0 is true!!
    ```

<!--list-separator-->

-  まとめ

    微妙に違ってて間違えそう.
    表でまとめておく.

    | 言語   | true を示すもじ | 0 の扱い               |
    |------|------------|---------------------|
    | julia  | true       | false (convert(Bool,0) |
    | perl   | 1          | false                  |
    | python | True       | false                  |
    | R      | TRUE       | false                  |
    | ruby   | true/TRUE  | true                   |

    もう既にまとめがあったのでこっちを参照した方がよいでしょう.
    <http://blog.mirakui.com/entry/20090604/truefalse>


### 整数及び浮動小数点 {#整数及び浮動小数点}

<!--list-separator-->

-  julia

    typeof: Int64, Float64

    ```julia
    # 1.0 と書くと自動で Float64
    # 1   と書くと自動で Int64
    println("type of 1.0=",typeof(1.0))
    println("type of 1  =",typeof(1))

    x=2
    y=1.0
    # 自動で型を Float64 にしてくれる.
    println("x*y=",x*y)
    # 累乗は ^ で書く(** ではない. LaTeX 数式)
    println("x^2=",x^2)
    println("y/x=",y/x)
    # 2*x は 2x と書ける(必要あるのかな...)
    println("2x-3y=",2x-3y)
    # +, * を関数とみなして後ろに引数, 的な書き方もできる.
    # なるほど. 一貫してていいような.
    println("10+20=",+(10,20))
    println("10*20=",*(10,20))

    # 複素数 im
    # あんまり使わないと思うけどとりあえず書いておく.
    x=1+2im
    println("1+2i=",x)
    y=1-2im
    println("1-2i=",y)
    x*y
    println("x*y=",x*y)

    # "" の中で変数を書かせたいときは, $変数 と書くとよい.
    println("x=$x")
    println("x+y=$(x+y)")
    ```

    ```text
    type of 1.0=Float64
    type of 1  =Int64
    x*y=2.0
    x^2=4
    y/x=0.5
    2x-3y=1.0
    10+20=30
    10*20=200
    1+2i=1 + 2im
    1-2i=1 - 2im
    x*y=5 + 0im
    x=1 + 2im
    x+y=2 + 0im
    ```

    julia が他のと違うのは, 2x 的な表現で書けること位.
    何か気持ち悪いので多分使わないと思うけど&hellip;

    以下別の言語でどーかくのか.
    累乗だけ書いておきます.

<!--list-separator-->

-  perl

    ```perl
    use strict;
    use warnings;
    my $x=10;
    my $y=$x**3;
    print $y."\n";
    ```

    ```text
    1000
    ```

<!--list-separator-->

-  python

    ```python
    x=10
    y=x**3
    print(y)
    ```

    ```text
    1000
    ```

<!--list-separator-->

-  R

    ```R
    x <- 10
    y <- x**3
    y
    z <- x^3  # これもいける！！
    z
    ```

    ```text
    [1] 1000
    [1] 1000
    ```

<!--list-separator-->

-  ruby

    ```ruby
    x = 10
    y = x**3
    puts y
    ```

    ```text
    1000
    ```

<!--list-separator-->

-  まとめ

    一応まとめておきます.
    julia だけ累乗は 2^3 みたいに書くらしい.
    こういうオリジナリティいらないんだけどなー(注: R でも同じように書けるっぽい).
    ついつい 2\*\*3 って書いてしまいそう.

    | 言語   | 累乗   |
    |------|------|
    | julia  | 2^3    |
    | perl   | 2\*\*3 |
    | python | 2\*\*3 |
    | R      | 2\*\*3 |
    | ruby   | 2\*\*3 |


### 文字列 {#文字列}

typeof: String

文字列操作は自分の場合 perl でやったほうが早そう.
なので julia での書き方だけさらっと見ておく.

```julia { linenos=true, linenostart=1 }
# 文字列の連結には, 何と "*" を使う.
# 何でこの記号なのか...
# わからんけど何か深い理由があるんだろう.
# つーか perl と同じ "." とか python, Java の "+" でいいような...
fb = "foo" * "bar"
println("concat foo and  bar = foo * bar: ",fb)

s="Charlie don't surf"
# perl でもおなじみの split 関数
println(split(s))

# 文字列の置換
# この辺は実際に使うようになってから詳しく調べよう
println(replace(s,"surf","ski"))

# split(文字列,分割文字)
println(split("fee,fi,fo",","))

# trim
# 前後の空白取り除きには strip という関数がある.
println(strip(" foobar "))

# 文字列の中から数値をみつける.
println(match(r"(\d+)","Top 10"))
```

```text
concat foo and  bar = foo * bar: foobar
SubString{String}["Charlie","don't","surf"]
Charlie don't ski
SubString{String}["fee","fi","fo"]
foobar
RegexMatch("10", 1="10")
```


### タプル {#タプル}

<!--list-separator-->

-  julia

    typeof: Tuple, Array

    ```julia { linenos=true, linenostart=1 }
    # tuple の宣言
    # x = ("foo","bar") でもよい.
    # x = "foo", "bar"  でもよい.
    x=tuple("foo","bar")
    println(x)
    println(typeof(x))
    w1, w2 = x
    println(w1)
    print(length(x))
    ```

    ```text
    ("foo","bar")
    Tuple{String,String}
    foo
    2
    ```

<!--list-separator-->

-  python

    python での宣言

    ```python
    x=tuple([1,2,3])
    y=(2,3,4)
    z=x+y
    print(z)
    print(type(z))
    print(len(z))
    for p in z:
        print(p)
    ```

    ```text
    (1, 2, 3, 2, 3, 4)
    <class 'tuple'>
    6
    1
    2
    3
    2
    3
    4
    ```

<!--list-separator-->

-  まとめ

    まとめ表です.

    | 言語   | 宣言           | 長さ      |
    |------|--------------|---------|
    | julia  | tuple(1,2,3)   | length(x) |
    | python | tuple([1,2,3]) | len(x)    |


### 配列 {#配列}

<!--list-separator-->

-  julia

    julia では配列の添字は 1 はじまり!!

    ```julia { linenos=true, linenostart=1 }
    # 配列の宣言
    x= [10,20,30,40]
    println(x)
    println(typeof(x))
    println("x[end  ]=",x[end])
    println("x[end-1]=",x[end-1])
    println("x[1:3]  =",x[1:3])
    println("x[2:end]=",x[2:end])
    ```

    ```text
    [10,20,30,40]
    Array{Int64,1}
    x[end  ]=40
    x[end-1]=30
    x[1:3]  =[10,20,30]
    x[2:end]=[20,30,40]
    ```

    ```julia
    # 文字列と配列
    # 部分文字列
    println("foobar"[3:end])
    ```

    ```text
    obar
    ```

    配列に関する書き方いろいろ.

    ```julia { linenos=true, linenostart=1 }

    # 配列について
    a=[1,2,3]  # 列ベクトル
    @printf("array a = %s\n", a)

    # "," をつけないでかくこともできる.
    b=[1 2 3]  # 行ベクトルになる.
    @printf("array b = %s\n", b)

    # 行列は以下のように宣言
    mat=[1 4 7; 2 5 8; 3 6 9]
    @printf("mat[2,1]  =%d\n",mat[2,1]) # 2 行 1 列目
    @printf("mat[1,3]  =%d\n",mat[1,3])
    @printf("mat[1,end]=%d\n",mat[1,end])
    @printf("mat[4]    =%d\n",mat[4])
    @printf("mat[end]  =%d\n",mat[end])
    @printf("mat=%s\n",mat)
    @printf("mat'=%s\n",mat')  # 転置行列 には ' をつける
    @printf("mat'=%s\n",transpose(mat)) # transpose 関数でもよい
    # exit()

    col=[1,2,3] # 列ベクトル
    row=[1 2 3] # 行ベクトル

    inn=row*col # 1 つしか要素を持たない配列
    @printf("inner product=%d\n",inn[1]) # 要素は 1 から始まる.

    # 型の表示
    println(typeof(inn))

    # 配列初期化
    xs = zeros(Float64,5)  # 配列を 0 で初期化
    print("xs =")
    println(xs)

    xs2=[0.0 for i in 1:5] # リスト内包表記
    @printf("xs2=%s\n",xs2)

    x1=ones(Float64,5) # 1 で初期化
    # x1=ones(5)       # Float64 は省略可能
    @printf("x1=%s\n",x1)

    # 単位行列
    mt0=eye(Float64,3)
    @printf("mt0=%s\n",mt0)

    # 3x4 行列(初期化なし)
    m34=Array(Float64,(3,4))
    # 適当な値が入ってる
    @printf("m34=%s\n",m34)
    ```

    ```text
    array a = [1,2,3]
    array b = [1 2 3]
    mat[2,1]  =2
    mat[1,3]  =7
    mat[1,end]=7
    mat[4]    =4
    mat[end]  =9
    mat=[1 4 7; 2 5 8; 3 6 9]
    mat'=[1 2 3; 4 5 6; 7 8 9]
    mat'=[1 2 3; 4 5 6; 7 8 9]
    inner product=14
    Array{Int64,1}
    xs =[0.0,0.0,0.0,0.0,0.0]
    xs2=[0.0,0.0,0.0,0.0,0.0]
    x1=[1.0,1.0,1.0,1.0,1.0]
    mt0=[1.0 0.0 0.0; 0.0 1.0 0.0; 0.0 0.0 1.0]
    m34=[2.22637e-314 2.22637e-314 0.0 0.0; 2.22619e-314 2.22619e-314 0.0 0.0; 2.22619e-314 2.22619e-314 0.0 0.0]
    ```

    他言語との比較用

    ```julia { linenos=true, linenostart=1 }
    ar = [ i*2 for i in 1:9 ]
    println(length(ar))
    push!(ar,1)
    unshift!(ar,2)
    pop!(ar)
    shift!(ar)
    ax=[1,2]
    append!(ar,ax)
    println(ar)
    ```

    ```text
    9
    [2,4,6,8,10,12,14,16,18,1,2]
    ```

<!--list-separator-->

-  perl

    ```perl { linenos=true, linenostart=1 }
    use strict;
    use warnings;
    use Data::Dumper;

    my $arr=[1 .. 9];
    @$arr = map {$_*2} @$arr;

    print scalar(@$arr)."\n";
    push(@$arr,1);            # 後ろ くっつけ
    unshift(@$arr,1);         # 前   くっつけ
    pop(@$arr);               # 後ろ 削除
    shift(@$arr);             # 前   削除
    my @ax=(1,2);
    push(@$arr,@ax);

    print Data::Dumper->Dump([$arr]);
    ```

    ```text
    9
    $VAR1 = [
              2,
              4,
              6,
              8,
              10,
              12,
              14,
              16,
              18,
              1,
              2
            ];
    ```

<!--list-separator-->

-  python

    ```python { linenos=true, linenostart=1 }
    arr = [ i*2 for i in range(1,10)]
    print(len(arr))  # 長さ
    arr.append(1)    # 後ろにくっつける
    arr.insert(0,2)  # 前(0 番目)にくっつける
    arr.pop()        # 後ろを削除
    arr.pop(0)       # 前(0 番目)を削除
    ax = [1,2]
    arr.extend(ax)   # 後ろにくっつける
    print(arr)
    ```

    ```text
    9
    [2, 4, 6, 8, 10, 12, 14, 16, 18, 1, 2]
    ```

<!--list-separator-->

-  R

    R も添え字は 1 からはじまります.

    ```R { linenos=true, linenostart=1 }
    ar <- 2*seq(1:9)
    length(ar)

    # push
    ar <- append(ar,1)
    # unshift
    ar <- append(ar,2,1)  # append(array,value,index)
    # pop
    ar <- ar[-length(ar)]
    # shift
    ar <- ar[-1]
    # extend
    ax <-c(1,2)
    ar <-append(ar,ax,length(ar))
    ar
    ```

    ```text
    [1] 9
     [1]  2  4  6  8 10 12 14 16 18  1  2
    ```

<!--list-separator-->

-  ruby

    ```ruby { linenos=true, linenostart=1 }
    arr = [*1..9]
    arr = arr.map {|i| i*2}
    puts arr.length
    arr.push(1)
    arr.unshift(2)
    arr.pop
    arr.shift
    ax = [1,2]
    arr.concat(ax)
    print(arr)
    ```

    ```text
    9
    [2, 4, 6, 8, 10, 12, 14, 16, 18, 1, 2]
    ```

<!--list-separator-->

-  numpy

    ```python { linenos=true, linenostart=1 }
    import numpy as np
    ar = np.array([ i*2 for i in range(1,10)])
    print(len(ar))
    ar = np.append(ar,1)
    ar = np.insert(ar,0,2)
    ar = np.delete(ar,-1)
    ar = np.delete(ar, 0)
    ax = [1,2]
    ar = np.append(ar,ax)
    print(ar)
    ```

    ```text
    9
    [ 2  4  6  8 10 12 14 16 18  1  2]
    ```

<!--list-separator-->

-  まとめ

    書き方が似ててややこしいので以下にまとめておく.

    | 言語   | length     | push           | unshift          | pop             | shift          | extend                |
    |------|------------|----------------|------------------|-----------------|----------------|-----------------------|
    | julia  | length(a)  | push!(a)       | unshift!(a)      | pop!(a)         | shift!(a)      | append!(a,x)          |
    | perl   | length(@a) | push(@a,$x)    | unshift(@a,$x)   | pop(@a)         | shift(@a)      | push(@a,@x)           |
    | python | len(a)     | a.append(x)    | a.insert(0,x)    | a.pop()         | a.pop(0)       | a.extend(x)           |
    | R      | length(a)  | append(a,1)    | append(a,x,1)    | a[-length(a)]   | a[-1]          | append(a,x,length(a)) |
    | ruby   | a.length   | a.push(x)      | a.unshift(x)     | a.pop           | a.shift        | a.concat(x)           |
    | numpy  | len(a)     | np.append(a,x) | np.insert(a,0,x) | np.delete(a,-1) | np.delete(a,0) | np.append(a,x)        |
    | js     | a.length   | a.push(x)      | a.unshift(x)     | a.pop()         | a.shift()      | a.concat(x)           |


### 辞書(hash) {#辞書--hash}

<!--list-separator-->

-  julia

    typeof: Dict

    ```julia { linenos=true, linenostart=1 }
    # tuple は小文字なのに Dict は大文字. おぼえにくい.
    # {} ではなく () で囲む.
    # アクセスは hash["key"] で, 配列と同じような書き方.
    hash = Dict("name" => "Frodo", "age"=>33)
    println(typeof(hash))
    println("hash=",hash)
    println("name=",hash["name"])
    println("age =",hash["age"])
    ```

    ```text
    Dict{String,Any}
    hash=Dict{String,Any}(Pair{String,Any}("name","Frodo"),Pair{String,Any}("age",33))
    name=Frodo
    age =33
    ```

<!--list-separator-->

-  perl

    ```perl { linenos=true, linenostart=1 }
    use strict;
    use warnings;
    use Data::Dumper;
    my $hash={name=>'Frodo',age=>33};
    print Data::Dumper->Dump([$hash]);
    print $hash->{'name'}."\n";
    # print $hash->['name']."\n";  # エラーとなる.
    # 以下のようにも書ける.
    my %hash=(name=>'Frodo', agen=>33);
    print $hash{name}."\n";
    # print $hash['name']."\n";    # こんなふうには書けない.
    ```

    ```text
    $VAR1 = {
              'name' => 'Frodo',
              'age' => 33
            };
    Frodo
    Frodo
    ```

<!--list-separator-->

-  python

    ```python { linenos=true, linenostart=1 }
    hash={'name':'Frodo','age':33}
    print(hash)
    print(hash['name'])
    ```

    ```text
    {'age': 33, 'name': 'Frodo'}
    Frodo
    ```

<!--list-separator-->

-  ruby

    ```ruby { linenos=true, linenostart=1 }
    hash = {'name'=>'Frodo','age'=>33}
    puts hash
    puts hash['age']
    ```

    ```text
    {"name"=>"Frodo", "age"=>33}
    33
    ```

<!--list-separator-->

-  js

    ```js { linenos=true, linenostart=1 }
    hash = {'name':'Frodo',age:33}
    console.log(hash)
    console.log(hash['name'])
    ```

    ```text
    { name: 'Frodo', age: 33 }
    Frodo
    ```

<!--list-separator-->

-  まとめ

    以下に書き方をまとめる.
    R はパッケージをインストールしないとダメっぽいので省略.
    その代わり JavaScript をいれてみた.

    | 言語   | 定義            | アクセス        |
    |------|---------------|-------------|
    | julia  | Dict(key:value) | hash["key"]     |
    | perl   | {key=&gt;value} | $hash-&gt;{key} |
    | python | {key:value}     | hash["key"]     |
    | ruby   | {key=&gt;value} | hash["key"]     |
    | js     | {key:value}     | hash["key"]     |


## Basic file I/O {#basic-file-i-o}

ファイル書き込み標準的な書き方でわかりやすい.
ファイルへの書き込みは print ではなく write

```julia { linenos=true, linenostart=1 }
f=open("newfile.txt", "w")
write(f,"testing\n")
write(f,"more testing\n")
close(f)
```

ファイル読み込み
readall(f) でファイル中身を読み込み

```julia { linenos=true, linenostart=1 }
f=open("newfile.txt","r")
x=readall(f)
print(x)
close(f)
```

```text
testing
more testing
```

file 読み書きについてはまた別途.


## 繰り返し {#繰り返し}


### julia {#julia}

for 文は in を使って書く.
python みたいにいちいち ":" を使わなくてよい.
end で終わる ruby みたいな書き方.
終わりがはっきりしててわかりやすいとおもう.

```julia { linenos=true, linenostart=1 }
actions = ["surf","ski"]
for act in actions
    println("Chalie don't $act")
end

for i in 1:3
    println(i)
end
```

```text
Chalie don't surf
Chalie don't ski
1
2
3
```

Dictionary(hash) についての繰り返しもできる.

```julia { linenos=true, linenostart=1 }
d = Dict("name"=>"Frodo","age"=>33)
println(keys(d))
println(typeof(keys(d)))
# collect で Array にする
println(collect(keys(d)))
println(typeof(collect(keys(d))))
```

```text
String["name","age"]
Base.KeyIterator{Dict{String,Any}}
String["name","age"]
Array{String,1}
```

```julia { linenos=true, linenostart=1 }
d = Dict("name"=>"hoge","age"=>32)
println(keys(d))
for k in keys(d)
    @printf("key=%s value=%s\n",k,d[k])
end
println(collect(keys(d)))
for k in collect(keys(d))
    @printf("key=%s value=%s\n",k,d[k])
end
```

```text
String["name","age"]
key=name value=hoge
key=age value=32
String["name","age"]
key=name value=hoge
key=age value=32
```

どっちもけっかは一緒のようだ.

```julia { linenos=true, linenostart=1 }
x_values=[1,2,3,4]
for x in x_values
    println(x*x)
end

for i in 1:length(x_values)
    println(x_values[i] * x_values[i])
end
```

```text
1
4
9
16
1
4
9
16
```

二つの配列を同時に回すときは
zip という関数を使えばよいらしいです.
python の zip と同じ感じ.
便利.

```julia { linenos=true, linenostart=1 }
countries=("Japan","Korea","China")
cities   =("Tokyo","Seoul","Beijing")
for (cont,city) in zip(countries,cities)
    println("The capital of $cont is $city")
end
```

```text
The capital of Japan is Tokyo
The capital of Korea is Seoul
The capital of China is Beijing
```

python enumerate と同様な感じでも書けるみたい

```julia { linenos=true, linenostart=1 }
countries=("Japan","Korea","China")
cities   =("Tokyo","Seoul","Beijing")
for (i,cont) in enumerate(countries)
    city = cities[i]
    println("The capital of $cont is $city")
end
```

```text
The capital of Japan is Tokyo
The capital of Korea is Seoul
The capital of China is Beijing
```

以下比較用のるーぷ

```julia { linenos=true, linenostart=1 }
for i in 1:9
    println(i)
end
```

```text
1
2
3
4
5
6
7
8
9
```


### perl {#perl}

```perl { linenos=true, linenostart=1 }
use strict;
use warnings;

my @ar=(1..9);
for (@ar) {
  print $_."\n";
}
```

```text
1
2
3
4
5
6
7
8
9
```


### python {#python}

range(1,10) と書くと 1 から 9 までな点にちゅういする.

```python { linenos=true, linenostart=1 }
for i in range(1,10):
    print(i)
```

```text
1
2
3
4
5
6
7
8
9
```


### ruby {#ruby}

```ruby { linenos=true, linenostart=1 }
for i in 1..9
  puts i
end
```

```text
1
2
3
4
5
6
7
8
9
```


### R {#r}

```R { linenos=true, linenostart=1 }
for(x in 1:9) {
    print(x)
}
```

```text
[1] 1
[1] 2
[1] 3
[1] 4
[1] 5
[1] 6
[1] 7
[1] 8
[1] 9
```


### js {#js}

```js { linenos=true, linenostart=1 }
var ar=[]
for(var i=1;i<10;i++) {
  ar.push(i);
  // console.log(i)
}
for(var x of ar) {
  console.log(x);
}
console.log(Array.from(new Array(9),(val,index)=>index+1));
```

```text
1
2
3
4
5
6
7
8
9
[ 1, 2, 3, 4, 5, 6, 7, 8, 9 ]
```


### まとめ {#まとめ}

for 文のかきかたまとめ.

| 言語   | for 文                   | range 1 から 9 まで |
|------|-------------------------|-----------------|
| julia  | for x in ar &hellip; end | 1:9             |
| perl   | for (@ar) {}             | (1..9)          |
| python | for x in ar:             | range(1,10)     |
| ruby   | for x in ar &hellip; end | 1..9            |
| R      | for(x in ar) {}          | 1:9             |
| js     | for(x of ar) {}          |                 |


### 内包表記 {#内包表記}

<!--list-separator-->

-  julia

    julia でのリスト内包表記いろいろ

    ```julia
    dbls = [2i for i in 1:4]   # 2x 的な書き方をつかってます
    println(dbls)

    anmls = ["dog","cat","bird"]
    pls   = [a * "s" for a in anmls]  # * は文字列連結の意味であることに注意
    println(pls)

    # 内包表記で二次元配列も作れる
    # python でも出来るんだろーか?
    p = [i+j for i in 1:3, j in 4:6]
    println(p)

    # 辞書(hash) もこれで作れる
    h = ["$i" => i for i in 1:3]
    println(h)
    ```

    ```text
    [2,4,6,8]
    String["dogs","cats","birds"]
    [5 6 7; 6 7 8; 7 8 9]
    Dict("1"=>1,"2"=>2,"3"=>3)
    ```

<!--list-separator-->

-  python

    python でのかきかた

    ```python { linenos=true, linenostart=1 }
    dbls=[ 2*i for i in range(1,5)]
    print(dbls)

    anmls = ["dog","cat","bird"]
    pls   = [ a + "s" for a in anmls]
    print(pls)

    # 行列は無理っぽい
    # p = [i+j for i in range(1,4), j in range(4,7)]

    # hash もそのままでは無理っぽい
    # h = [ i=>i for i in range(1,4)]
    ```

    ```text
    [2, 4, 6, 8]
    ['dogs', 'cats', 'birds']
    ```


## 比較 {#比較}


### julia {#julia}

```julia { linenos=true, linenostart=1 }
x=1

# x==2 であるかどうか. false
println(x==2)

# x が 3 じゃないかどうか. true
println(x!=3)

# こんな感じでも書ける
println(1<2<3)
println(1<=2<=3)

# 上でもかいたけど 1 は自動で true に変換してくれない
if(convert(Bool,1))
    println("convert(Bool,1) is true")
end

# and と or
println(true && false)  # false
println(true || false)  # true
```

```text
false
true
true
true
convert(Bool,1) is true
false
true
```

ごく簡単なれいでくらべてみよう.


### perl {#perl}

```perl { linenos=true, linenostart=1 }
use strict;
use warnings;
my $x=1;
print($x==2); # 何と, 何も書き出されない(undef ってこと?).
print("\n");
print($x!=3); # 1
print("\n");
if($x) {
   print("1 is true in perl\n");
}
print(1 and 0);   # 0
print("\n");
print(1 or  0);   # 1
```

```text

1
1 is true in perl
0
1
```


### python {#python}

```python { linenos=true, linenostart=1 }
x=1
print(x==2)
print(x!=3)
print(1<2<3)
print(1<=2<=3)
# 1 は true
if(1):
    print("1 is true in python")
# and or はそのまま書けばよい.
print(True and False)
print(True or  False)
```

```text
False
True
True
True
1 is true in python
False
True
```


### ruby {#ruby}

```ruby { linenos=true, linenostart=1 }
x=1
puts(x==2)
puts(x!=3)
if(x)
    puts("1 is true in ruby")
end
```

```text
false
true
1 is true in ruby
```


### R {#r}

```R { linenos=true, linenostart=1 }
x <- 1
x==2
x!=3
if(x) {
    print("1 is true in R")
}
```

```text
[1] FALSE
[1] TRUE
[1] "1 is true in R"
```


## 関数 {#関数}


### julia {#julia}

```julia { linenos=true, linenostart=1 }
function func(a,b)
    return a*b
end

# こんな感じでも関数を定義できる.
f(x) = sin(1/x)

# default 値の設定
function hoge(x,a=1)
     return exp(cos(a*x))
end

# keyword でアクセスする引数の指定. ";"
# a,b は普通にアクセス
# max, min は max=, min= としてアクセス
function fuga(a,b; max=5,min=2)
    x = a + b
    if(x>max)
       return max
    end
    if(x<min)
       return min
    end
    return x
end

k = func(2,5)
p = f(1.0)
q = hoge(pi)
r = hoge(pi,2)
c = fuga(2,4)
d = fuga(2,4,max=10)
println(k)
println(p)
println(q)
println(r)
println(c)
println(d)
```

```text
10
0.8414709848078965
0.36787944117144233
2.718281828459045
5
6
```


### まとめ {#まとめ}

比較表だけかいてみる.
perl だけちょっとちがう感じ. 引数をかっこで渡さない.

|        | 関数定義のやり方     |
|--------|--------------|
| julia  | function hoge()  end |
| perl   | sub hoge { }         |
| python | def hoge()           |
| ruby   | def hoge()    end    |
| js     | function hoge() {  } |
