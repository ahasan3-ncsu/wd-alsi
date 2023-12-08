set DIR SiMg_*
echo $DIR

for D in $DIR
    cd $D
    echo $D

    set dir *
    echo $dir

    for d in $dir
        ../gbe.py {$d}/relax*
    end

    cd ..
end

tail -n +1 */gbe_tilt.txt >all_data.txt
