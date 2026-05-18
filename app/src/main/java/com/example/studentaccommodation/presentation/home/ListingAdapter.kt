
package com.example.studentaccommodation.presentation.home
import android.view.*
import androidx.recyclerview.widget.*
import com.example.studentaccommodation.data.local.Accommodation
import com.example.studentaccommodation.databinding.ItemListingBinding

class ListingAdapter(private val onClick: (Accommodation) -> Unit) : ListAdapter<Accommodation, ListingAdapter.ViewHolder>(DiffCallback) {
    class ViewHolder(val binding: ItemListingBinding) : RecyclerView.ViewHolder(binding.root)
    override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): ViewHolder {
        return ViewHolder(ItemListingBinding.inflate(LayoutInflater.from(parent.context), parent, false))
    }
    override fun onBindViewHolder(holder: ViewHolder, position: Int) {
        val item = getItem(position)
        holder.binding.tvTitle.text = item.title
        holder.binding.tvPrice.text = "BWP ${item.price}"
        holder.binding.tvLocation.text = item.location
        holder.binding.root.setOnClickListener { onClick(item) }
    }
    object DiffCallback : DiffUtil.ItemCallback<Accommodation>() {
        override fun areItemsTheSame(old: Accommodation, new: Accommodation) = old.id == new.id
        override fun areContentsTheSame(old: Accommodation, new: Accommodation) = old == new
    }
}
